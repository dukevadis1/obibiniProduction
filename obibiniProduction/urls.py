"""
URL configuration for obibiniProduction project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path
from .views import (
    about,
    home,
    impact_guide,
    process_guide,
    production,
    project_album,
    project_gallery,
    services,
    topic_guide,
)

urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('services/', services, name='services'),
    path('production/', production, name='production'),
    path('projects/', project_gallery, name='project_gallery'),
    path('projects/<slug:slug>/', project_album, name='project_album'),
    path('impact/collaborate-locally/', impact_guide, {'slug': 'collaborate-locally'}, name='impact_collaborate'),
    path('impact/pathways-to-work/', impact_guide, {'slug': 'pathways-to-work'}, name='impact_work'),
    path('impact/compete-through-trust/', impact_guide, {'slug': 'compete-through-trust'}, name='impact_trust'),
    path('production/know-the-material/', topic_guide, {'slug': 'know-material'}, name='guide_material'),
    path('production/receive-inspect/', process_guide, {'slug': 'receive-inspect'}, name='guide_receive'),
    path('production/sort-to-specification/', process_guide, {'slug': 'sort-to-spec'}, name='guide_sort'),
    path('production/prepare-the-stream/', process_guide, {'slug': 'prepare-stream'}, name='guide_prepare'),
    path('production/process-and-verify/', process_guide, {'slug': 'process-verify'}, name='guide_verify'),
    path('production/keep-the-proof/', topic_guide, {'slug': 'keep-proof'}, name='guide_proof'),
    path('store/', include('store.urls')),
    path('admin/', admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
