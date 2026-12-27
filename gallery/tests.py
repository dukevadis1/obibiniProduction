from io import BytesIO
from tempfile import TemporaryDirectory

from PIL import Image

from django.contrib.auth import get_user_model
from django.contrib.staticfiles import finders
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.test import override_settings
from django.urls import reverse

from obibiniProduction.process_guides import IMPACT_GUIDES

from .models import (
    ProductionStep,
    ProductionVideo,
    ProjectAlbum,
    ProjectPhoto,
    RecyclingPhoto,
    Service,
)


class GalleryAndInformationPagesTests(TestCase):
    def test_home_uses_twenty_licensed_cropped_photos(self):
        response = self.client.get(reverse('home'))
        photos = RecyclingPhoto.objects.filter(is_active=True)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(photos.count(), 20)
        self.assertEqual(response.content.decode().count('class="carousel-dot"'), 20)
        for photo in photos:
            self.assertTrue(photo.image)
            self.assertTrue(photo.image.storage.exists(photo.image.name))
            self.assertTrue(photo.attribution)
            self.assertTrue(photo.source_url)
            self.assertTrue(photo.license_name)
            self.assertTrue(photo.license_url)
            self.assertTrue(photo.modification_note)
            with Image.open(photo.image.path) as image:
                self.assertEqual(image.size, (1600, 700))
        self.assertContains(response, 'No signed offtake yet')

    def test_about_and_services_pages_render_development_status(self):
        about_response = self.client.get(reverse('about'))
        services_response = self.client.get(reverse('services'))

        self.assertEqual(about_response.status_code, 200)
        self.assertContains(about_response, 'No signed offtake yet')
        self.assertContains(about_response, 'page-video-placeholder')
        self.assertContains(about_response, 'ABOUT VIDEO')
        self.assertLess(
            about_response.content.decode().index('class="page-video-slot"'),
            about_response.content.decode().index('class="about-hero-title"'),
        )
        self.assertEqual(services_response.status_code, 200)
        self.assertEqual(Service.objects.filter(is_active=True).count(), 3)
        self.assertContains(services_response, 'In development')
        self.assertContains(services_response, 'service-pet-sorting.webp')
        self.assertContains(services_response, 'PET SORTING · REFERENCE IMAGE')
        self.assertContains(services_response, 'page-video-placeholder')
        self.assertContains(services_response, 'Choose a video for this page in Admin')

    def test_services_page_plays_the_video_selected_in_admin(self):
        video = ProductionVideo.objects.create(
            title='Services overview',
            category='Services',
            description='An overview for service visitors.',
            video_file='production/videos/services-overview.mp4',
            show_on_services_page=True,
        )

        response = self.client.get(reverse('services'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<video data-page-video controls playsinline preload="metadata"')
        self.assertContains(response, video.video_file.url)
        self.assertNotContains(response, 'page-video-placeholder')

    def test_about_page_uses_one_player_for_selected_video_playlist(self):
        first_video = ProductionVideo.objects.create(
            title='About video 1',
            video_file='production/videos/about-video-01.mp4',
            show_on_about_page=True,
            display_order=1,
        )
        second_video = ProductionVideo.objects.create(
            title='About video 2',
            video_file='production/videos/about-video-02.mp4',
            show_on_about_page=True,
            display_order=2,
        )

        response = self.client.get(reverse('about'))
        content = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(content.count('<video '), 1)
        self.assertEqual(content.count('class="page-video-option"'), 2)
        self.assertContains(response, first_video.video_file.url)
        self.assertContains(response, second_video.video_file.url)
        self.assertLess(content.index('class="page-video-player"'), content.index('class="about-hero-title"'))

    def test_about_principles_link_to_relevant_guides(self):
        response = self.client.get(reverse('about'))
        destinations = ('impact_collaborate', 'guide_proof', 'impact_work')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode().count('class="about-principle"'), 3)
        for route_name in destinations:
            self.assertContains(response, f'href="{reverse(route_name)}"')

    def test_services_page_uses_one_player_for_selected_video_playlist(self):
        first_video = ProductionVideo.objects.create(
            title='Services video 1',
            video_file='production/videos/services-video-01.mp4',
            show_on_services_page=True,
            display_order=4,
        )
        second_video = ProductionVideo.objects.create(
            title='Services video 2',
            video_file='production/videos/services-video-02.mp4',
            show_on_services_page=True,
            display_order=5,
        )

        response = self.client.get(reverse('services'))
        content = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(content.count('<video '), 1)
        self.assertEqual(content.count('class="page-video-option"'), 2)
        self.assertContains(response, first_video.video_file.url)
        self.assertContains(response, second_video.video_file.url)
        self.assertContains(response, 'aria-pressed="true"')

    def test_admin_can_select_a_services_page_video(self):
        admin_user = get_user_model().objects.create_superuser(
            username='galleryadmin',
            email='galleryadmin@example.com',
            password='test-password',
        )
        self.client.force_login(admin_user)

        response = self.client.get(reverse('admin:gallery_productionvideo_add'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Page video slots')
        self.assertContains(response, 'name="show_on_services_page"')
        self.assertContains(response, 'name="show_on_about_page"')

    def test_production_page_shows_planned_steps_and_video_slots(self):
        response = self.client.get(reverse('production'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ProductionStep.objects.filter(is_active=True).count(), 4)
        self.assertEqual(ProductionVideo.objects.filter(is_active=True).count(), 3)
        self.assertEqual(response.content.decode().count('VIDEO COMING SOON'), 3)
        self.assertContains(response, 'not a claim of current facility operations')

    def test_process_guide_steps_link_to_educational_pages_with_photos(self):
        home_response = self.client.get(reverse('home'))
        guide_routes = (
            ('guide_receive', 'Receive &amp; inspect'),
            ('guide_sort', 'Sort to specification'),
            ('guide_prepare', 'Prepare the stream'),
            ('guide_verify', 'Process &amp; verify'),
        )

        self.assertEqual(home_response.status_code, 200)
        for route_name, title in guide_routes:
            guide_url = reverse(route_name)
            self.assertContains(home_response, guide_url)

            response = self.client.get(guide_url)
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, title)
            self.assertContains(response, 'process-guide-photo')
            self.assertContains(response, 'Stage-ready checklist')

    def test_approach_cards_link_to_material_spec_and_proof_guides(self):
        home_response = self.client.get(reverse('home'))
        guide_routes = (
            ('guide_material', 'Know the material', 'The number 1 / PET mark'),
            ('guide_sort', 'Sort to specification', 'What form of PET do you buy today?'),
            ('guide_proof', 'Keep the proof', 'Label evidence honestly'),
        )

        self.assertEqual(home_response.status_code, 200)
        for route_name, title, learning_detail in guide_routes:
            guide_url = reverse(route_name)
            self.assertContains(home_response, guide_url)

            response = self.client.get(guide_url)
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, title)
            self.assertContains(response, learning_detail)
            self.assertContains(response, 'process-guide-photo')

    def test_impact_pillars_link_to_informative_pages(self):
        home_response = self.client.get(reverse('home'))
        impact_routes = (
            ('impact_collaborate', 'Collaborate locally', 'Listen before proposing'),
            ('impact_work', 'Build pathways to work', 'Make access fair and clear'),
            ('impact_trust', 'Compete through trust', 'Keep evidence with each batch'),
        )

        self.assertEqual(home_response.status_code, 200)
        for route_name, title, guide_detail in impact_routes:
            guide_url = reverse(route_name)
            self.assertContains(home_response, guide_url)

            response = self.client.get(guide_url)
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, title)
            self.assertContains(response, guide_detail)
            self.assertContains(response, 'impact-guide-photo')
            self.assertContains(response, 'impact-vision-card')
            self.assertContains(response, 'Vision images, not proof of operations.')
            self.assertContains(response, 'aria-current="page"')

            guide = next(item for item in IMPACT_GUIDES.values() if item['url_name'] == route_name)
            for image in [guide['hero_image'], *(item['file'] for item in guide['images'])]:
                self.assertContains(response, image.rsplit('/', 1)[-1])
                self.assertIsNotNone(finders.find(image), image)

    def test_project_gallery_lists_planned_albums_and_empty_album_pages(self):
        response = self.client.get(reverse('project_gallery'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ProjectAlbum.objects.filter(is_active=True).count(), 4)
        self.assertContains(response, 'These starter albums are planned categories')
        self.assertContains(response, 'Community clean-ups')
        self.assertContains(response, 'No photos yet')

        album = ProjectAlbum.objects.get(slug='community-clean-ups')
        detail_response = self.client.get(reverse('project_album', args=(album.slug,)))

        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, 'No project photos yet.')
        self.assertContains(detail_response, album.get_status_display())

    def test_project_album_displays_uploaded_photos_and_staff_upload_controls(self):
        with TemporaryDirectory() as media_root, override_settings(MEDIA_ROOT=media_root):
            album = ProjectAlbum.objects.get(slug='pet-collection-recovery')
            image_bytes = BytesIO()
            Image.new('RGB', (12, 12), color='green').save(image_bytes, format='PNG')
            photo = ProjectPhoto.objects.create(
                album=album,
                image=SimpleUploadedFile('collection.png', image_bytes.getvalue(), content_type='image/png'),
                alt_text='Community members sort collected PET bottles.',
                caption='Community PET sorting day',
            )

            detail_response = self.client.get(reverse('project_album', args=(album.slug,)))

            self.assertEqual(detail_response.status_code, 200)
            self.assertContains(detail_response, photo.alt_text)
            self.assertContains(detail_response, photo.caption)

            admin_user = get_user_model().objects.create_superuser(
                username='gallery-admin',
                email='gallery@example.com',
                password='test-password',
            )
            self.client.force_login(admin_user)
            admin_list_response = self.client.get(reverse('admin:gallery_projectalbum_changelist'))
            admin_response = self.client.get(reverse('admin:gallery_projectalbum_change', args=(album.pk,)))

            self.assertEqual(admin_list_response.status_code, 200)
            self.assertEqual(admin_response.status_code, 200)
            self.assertContains(admin_response, 'Upload a photo to preview it')
            self.assertContains(admin_response, 'name="photos-0-image"')
