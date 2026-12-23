from django.core.management.base import BaseCommand
from django.utils.translation import gettext_lazy as _

from django.contrib.auth import get_user_model

from faker import Faker

faker_uz = Faker('uz_UZ')
faker_ru = Faker('ru_RU')
faker_en = Faker()

User = get_user_model()



class Command(BaseCommand):
    
    help = 'Print a Hello hello massagessssss'
    
    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=10,
            help="Number of users to create (default: 10)",
        )
    
    def handle(self, *args, **options):
        
        count = options["count"]
            
        for i in range(count):
            username = faker_en.user_name()
            email = faker_en.email()
            
            biog_en = faker_en.text()
            biog_ru = faker_ru.text()    
            biog_uz = faker_uz.text()
            User.objects.create_user(
                username=username,
                email=email,
                password='defaultpassword',
                
                bio_en=biog_en,
                bio_ru=biog_ru,
                bio_uz=biog_uz,
                bio=biog_en,
            )
            self.stdout.write(
            self.style.SUCCESS(f"Successfully created user: {username} ({email})")
            )
        self.stdout.write(
        self.style.SUCCESS(f"Successfully created {count} users!")
        )







# versia 2
# class Command(BaseCommand):
    
#     help = 'Print a Hello hello massagessssss'
    
#     def add_arguments(self, parser):
#         parser.add_argument(
#             "--count",
#             type=int,
#             default=10,
#             help="Number of users to create (default: 10)",
#         )
    
#     def handle(self, *args, **options):
        
#         count = options["count"]
            
#         for i in range(count):
#             username = f"user{i+16}"
#             email = f"user{i+16}@example.com"
#             User.objects.create_user(
#                 username=username,
#                 email=email,
#                 password='defaultpassword',
#             )
#             self.stdout.write(
#             self.style.SUCCESS(f"Successfully created user: {username} ({email})")
#             )
#         self.stdout.write(
#         self.style.SUCCESS(f"Successfully created {count} users!")
#         )


# versia 1
# class Command(BaseCommand):
    
#     help = 'Print a Hello hello massagessssss'
    
#     def handle(self, *args, **options):
#         try:
#             User.objects.create_user(
#                 username='hello',
#                 email='hello@example.com',
#                 password='hello123',    
#                 bio='Hello, I am a test user.',
#                 bio_uz='Salom, men test foydalanuvchisiman.',
#                 bio_ru='Привет, я тестовый пользователь.',
#                 bio_en='Hello, I am a test user.',
#             )
#         except Exception as e:
#             self.stdout.write(
#                 self.style.ERROR(f"Error creating user: {e}")
#             )
#             return
        
#         else:
#             self.stdout.write(
#                 self.style.SUCCESS("Succesfully created user!")
#             )
            
#         finally:
#             self.stdout.write(
#                 self.style.SUCCESS("Command completed!")
#             )
        
    