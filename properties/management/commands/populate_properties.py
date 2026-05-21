from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import connection
from properties.models import Property


class Command(BaseCommand):
    help = 'Populate the database with 15 sample property listings for RentEase.'

    def handle(self, *args, **options):
        User = get_user_model()
        owner, created = User.objects.get_or_create(
            username='sample_owner',
            defaults={
                'email': 'owner@rentease.local',
                'role': 'owner',
                'first_name': 'Rent',
                'last_name': 'Ease',
            }
        )
        if created:
            owner.set_password('rent1234')
            owner.save()
            self.stdout.write(self.style.SUCCESS('Created sample owner user: sample_owner'))
        else:
            self.stdout.write('Using existing sample owner user: sample_owner')

        sample_properties = [
            {
                'title': 'Cozy Studio near Mall',
                'description': 'A compact, stylish studio with easy access to shopping and transit.',
                'price': 8500,
                'location': 'Kanpur',
                'property_type': 'flat',
                'image_url': 'https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Modern 2BHK with Balcony',
                'description': 'Light-filled 2 bedroom apartment with a private balcony.',
                'price': 14200,
                'location': 'Kanpur',
                'property_type': 'flat',
                'image_url': 'https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Compact Studio — City Centre',
                'description': 'Minimalist studio in the heart of the city with fast Wi-Fi.',
                'price': 7300,
                'location': 'Kanpur',
                'property_type': 'flat',
                'image_url': 'https://images.unsplash.com/photo-1494526585095-c41746248156?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Bright 1BHK in New Colony',
                'description': 'Freshly renovated 1 bedroom near parks and cafes.',
                'price': 9200,
                'location': 'Lucknow',
                'property_type': 'flat',
                'image_url': 'https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Sunny 2BHK near Riverfront',
                'description': 'Spacious apartment with river views and modern finishes.',
                'price': 16800,
                'location': 'Delhi',
                'property_type': 'flat',
                'image_url': 'https://images.unsplash.com/photo-1555993352-67c1e4bebf20?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Premium 3BHK Villa',
                'description': 'Luxury villa with an open kitchen, garden, and premium amenities.',
                'price': 23500,
                'location': 'Hyderabad',
                'property_type': 'house',
                'image_url': 'https://images.unsplash.com/photo-1570129477492-45a003537e1f?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Girls PG Hostel Delhi',
                'description': 'Safe and comfortable PG accommodation with meals included.',
                'price': 6500,
                'location': 'Delhi',
                'property_type': 'pg',
                'image_url': 'https://images.unsplash.com/photo-1493857671505-72967e2e2760?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Coworking Space Chennai',
                'description': 'Modern coworking space with meeting rooms and high-speed internet.',
                'price': 23000,
                'location': 'Chennai',
                'property_type': 'flat',
                'image_url': 'https://images.unsplash.com/photo-1552321554-5fefe8c9ef14?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Boys PG with AC Pune',
                'description': 'Clean PG rooms with AC and shared kitchen facilities.',
                'price': 7200,
                'location': 'Pune',
                'property_type': 'pg',
                'image_url': 'https://images.unsplash.com/photo-1493857671505-72967e2e2760?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Modern 2BHK Flat Kolkata',
                'description': 'Contemporary 2 bedroom flat close to malls and transit.',
                'price': 15400,
                'location': 'Kolkata',
                'property_type': 'flat',
                'image_url': 'https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Designer Penthouse',
                'description': 'A stunning penthouse apartment with city skyline views.',
                'price': 48000,
                'location': 'Mumbai',
                'property_type': 'flat',
                'image_url': 'https://images.unsplash.com/photo-1512917774080-9a485d4c5e9f?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Serene 1BHK by Garden',
                'description': 'Quiet 1 bedroom with garden views and premium furnishings.',
                'price': 11200,
                'location': 'Bengaluru',
                'property_type': 'flat',
                'image_url': 'https://images.unsplash.com/photo-1555993352-67c1e4bebf20?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Corporate Studio Office',
                'description': 'Stylish studio office suited for small teams and freelancers.',
                'price': 19500,
                'location': 'Pune',
                'property_type': 'flat',
                'image_url': 'https://images.unsplash.com/photo-1552321554-5fefe8c9ef14?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Large Family House',
                'description': 'Family-friendly house with multiple bedrooms and yard space.',
                'price': 27800,
                'location': 'Noida',
                'property_type': 'house',
                'image_url': 'https://images.unsplash.com/photo-1570129477492-45a003537e1f?auto=format&fit=crop&w=400&q=60',
            },
            {
                'title': 'Studio with City View',
                'description': 'Stylish studio with a panoramic city skyline view.',
                'price': 10400,
                'location': 'Jaipur',
                'property_type': 'flat',
                'image_url': 'https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?auto=format&fit=crop&w=400&q=60',
            },
        ]

        # Remove all existing sample properties so we can recreate fresh sequential IDs.
        Property.objects.all().delete()
        if connection.vendor == 'sqlite':
            with connection.cursor() as cursor:
                cursor.execute("DELETE FROM sqlite_sequence WHERE name='properties_property'")
                connection.commit()

        to_create = sample_properties[:15]
        created_count = 0
        for sample in to_create:
            Property.objects.create(
                title=sample['title'],
                description=sample['description'],
                price=sample['price'],
                location=sample['location'],
                property_type=sample['property_type'],
                owner=owner,
                is_available=True,
            )
            created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Created {created_count} sample properties.'))
        self.stdout.write(self.style.SUCCESS('Run the property listing page again to see the new entries.'))
