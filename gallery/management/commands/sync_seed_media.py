from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = 'Copy bundled media to the configured S3-compatible storage when missing.'

    def handle(self, *args, **options):
        if not settings.AWS_STORAGE_BUCKET_NAME:
            self.stdout.write('No media bucket configured; keeping local media files.')
            return

        source_root = settings.BASE_DIR / 'media'
        if not source_root.is_dir():
            raise CommandError(f'Bundled media directory is missing: {source_root}')

        uploaded = 0
        for source_path in sorted(source_root.rglob('*')):
            if not source_path.is_file():
                continue

            storage_name = Path(source_path.relative_to(source_root)).as_posix()
            if default_storage.exists(storage_name):
                continue

            with source_path.open('rb') as source_file:
                default_storage.save(storage_name, File(source_file, name=storage_name))
            uploaded += 1

        self.stdout.write(f'Uploaded {uploaded} bundled media file(s) to object storage.')
