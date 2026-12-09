from .models import DemoData

def seed_demo_data():

    demo_records = [
        {
            "name": "John Smith",
            "email": "john@gmail.com",
            "city": "Kathmandu"
        },
        {
            "name": "Sarah Wilson",
            "email": "sarah@gmail.com",
            "city": "Pokhara"
        },
        {
            "name": "Alex Brown",
            "email": "alex@gmail.com",
            "city": "Chitwan"
        },
        {
            "name": "David Miller",
            "email": "david@gmail.com",
            "city": "Butwal"
        },
        {
            "name": "Emma Watson",
            "email": "emma@gmail.com",
            "city": "Lalitpur"
        },
        {
            "name": "James Taylor",
            "email": "james@gmail.com",
            "city": "Biratnagar"
        },
        {
            "name": "Olivia Davis",
            "email": "olivia@gmail.com",
            "city": "Dharan"
        },
        {
            "name": "Michael Wilson",
            "email": "michael@gmail.com",
            "city": "Bhaktapur"
        }
    ]

    for record in demo_records:
        DemoData.objects.update_or_create(
            email=record["email"],
            defaults={
                "name": record["name"],
                "city": record["city"]
            }
        )

    print("Demo data inserted successfully!")