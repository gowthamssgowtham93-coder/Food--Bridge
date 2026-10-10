import json
from datetime import datetime, timedelta
from app import create_app
from models import db, User, FoodDonation, CollectionPlan, CollectionStop, Delivery, ImpactRecord
from services.route_optimizer import optimize_collection_route

def seed_database():
    app = create_app()
    with app.app_context():
        print("--- Resetting FoodBridge Database ---")
        db.drop_all()
        db.create_all()
        print("Clean database tables created.")

        now = datetime.utcnow()

        # ==========================================
        # 1. CREATE NGO (Recipient ~3 km away)
        # ==========================================
        ngo_user = User(
            username='hope_ngo',
            email='admin@hopenco.org',
            role='ngo',
            organization_name='Hope Community Food Relief (Demonstration)',
            phone='+91 98765 43210',
            address='Community Center 14, Eastern Boulevard (3.1 km from Campus)',
            latitude=12.9960,
            longitude=77.6180,
            people_to_feed=80,
            required_meals=80
        )
        ngo_user.set_password('password123')
        db.session.add(ngo_user)

        # ==========================================
        # 2. CREATE 3 VOLUNTEERS
        # ==========================================
        volunteers_data = [
            {
                'username': 'alex_volunteer',
                'email': 'alex@foodbridge.demo',
                'name': 'Alex Rivera (Lead Eco-Driver)',
                'phone': '+91 98765 11111',
                'address': 'Campus West Gate Volunteer Hub',
                'lat': 12.9710, 'lng': 77.5900
            },
            {
                'username': 'priya_volunteer',
                'email': 'priya@foodbridge.demo',
                'name': 'Priya Sharma (Student Route Volunteer)',
                'phone': '+91 98765 22222',
                'address': 'Hostel Complex Circle',
                'lat': 12.9750, 'lng': 77.5920
            },
            {
                'username': 'samir_volunteer',
                'email': 'samir@foodbridge.demo',
                'name': 'Samir Patel (Rapid Delivery Hero)',
                'phone': '+91 98765 33333',
                'address': 'Main Gate Transit Point',
                'lat': 12.9690, 'lng': 77.5940
            }
        ]

        volunteer_objs = []
        for v in volunteers_data:
            vol = User(
                username=v['username'],
                email=v['email'],
                role='volunteer',
                organization_name=v['name'],
                phone=v['phone'],
                address=v['address'],
                latitude=v['lat'],
                longitude=v['lng']
            )
            vol.set_password('password123')
            db.session.add(vol)
            volunteer_objs.append(vol)

        # Flush to get IDs
        db.session.flush()

        # ==========================================
        # 3. CREATE 15 DONOR PROVIDERS & DONATIONS
        # 9 Bakeries, 4 Small Restaurants, 2 Hostel Messes
        # ==========================================
        providers_spec = [
            # 9 BAKERIES
            {
                'username': 'sunrise_bakes',
                'name': 'Sunrise Artisan Bakes [Demo]',
                'type': 'Bakery',
                'address': 'Shop 4, College North Lane',
                'lat': 12.9725, 'lng': 77.5930,
                'food': 'Artisan Multigrain Bread & Brioches',
                'category': 'Bakery & Bread',
                'qty': 10,
                'storage': 'Ambient / Room Temp'
            },
            {
                'username': 'golden_crust',
                'name': 'Golden Crust Patisserie [Demo]',
                'type': 'Bakery',
                'address': '12 Avenue Road, Near Campus Gate 2',
                'lat': 12.9740, 'lng': 77.5960,
                'food': 'Croissants & Fruit Danish Pastries',
                'category': 'Bakery & Bread',
                'qty': 8,
                'storage': 'Ambient / Room Temp'
            },
            {
                'username': 'campus_crumb',
                'name': 'Campus Crumb Bakery [Demo]',
                'type': 'Bakery',
                'address': 'Crossroad 2, Student Corner',
                'lat': 12.9700, 'lng': 77.5920,
                'food': 'Assorted Sandwich Loaves & Rolls',
                'category': 'Bakery & Bread',
                'qty': 12,
                'storage': 'Ambient / Room Temp'
            },
            {
                'username': 'daily_loaf',
                'name': 'Daily Loaf & Bun [Demo]',
                'type': 'Bakery',
                'address': '18 Metro Link Road',
                'lat': 12.9760, 'lng': 77.5975,
                'food': 'Fresh Dinner Buns & Garlic Knots',
                'category': 'Bakery & Bread',
                'qty': 7,
                'storage': 'Ambient / Room Temp'
            },
            {
                'username': 'velvet_pastry',
                'name': 'Velvet Pastry Studio [Demo]',
                'type': 'Bakery',
                'address': '5 University Arcade',
                'lat': 12.9690, 'lng': 77.5980,
                'food': 'Muffins, Scones & Tea Cakes',
                'category': 'Bakery & Bread',
                'qty': 9,
                'storage': 'Ambient / Room Temp'
            },
            {
                'username': 'sweet_hearth',
                'name': 'Sweet Hearth Bakehouse [Demo]',
                'type': 'Bakery',
                'address': '8 West Campus Plaza',
                'lat': 12.9735, 'lng': 77.5910,
                'food': 'Whole Wheat Sourdough & Pitas',
                'category': 'Bakery & Bread',
                'qty': 14,
                'storage': 'Ambient / Room Temp'
            },
            {
                'username': 'oven_fresh',
                'name': 'Oven Fresh Bagels & Breads [Demo]',
                'type': 'Bakery',
                'address': '22 South Square Arcade',
                'lat': 12.9675, 'lng': 77.5950,
                'food': 'Sesame Bagels & Herb Bread',
                'category': 'Bakery & Bread',
                'qty': 6,
                'storage': 'Ambient / Room Temp'
            },
            {
                'username': 'sugar_spice',
                'name': 'Sugar & Spice Bake Corner [Demo]',
                'type': 'Bakery',
                'address': '31 Central Walkway',
                'lat': 12.9750, 'lng': 77.5935,
                'food': 'Stuffed Calzones & Veg Rolls',
                'category': 'Bakery & Bread',
                'qty': 11,
                'storage': 'Ambient / Room Temp'
            },
            {
                'username': 'morning_dough',
                'name': 'Morning Dough Boulangerie [Demo]',
                'type': 'Bakery',
                'address': '7 Varsity Lane',
                'lat': 12.9685, 'lng': 77.5915,
                'food': 'Baguettes & Sweet Brioche Buns',
                'category': 'Bakery & Bread',
                'qty': 8,
                'storage': 'Ambient / Room Temp'
            },

            # 4 SMALL RESTAURANTS
            {
                'username': 'college_curry',
                'name': 'College Curry Bowl Diner [Demo]',
                'type': 'Restaurant',
                'address': '102 Food Street',
                'lat': 12.9720, 'lng': 77.5990,
                'food': 'Steamed Rice, Dal & Mixed Vegetable Curry',
                'category': 'Cooked Meals',
                'qty': 15,
                'storage': 'Insulated Warm Container'
            },
            {
                'username': 'green_leaf',
                'name': 'Green Leaf Veg Bistro [Demo]',
                'type': 'Restaurant',
                'address': '14 Stadium Approach',
                'lat': 12.9770, 'lng': 77.5940,
                'food': 'Paneer Pulao, Chapati & Lentils',
                'category': 'Cooked Meals',
                'qty': 12,
                'storage': 'Insulated Warm Container'
            },
            {
                'username': 'spice_junction',
                'name': 'Spice Junction Cafe [Demo]',
                'type': 'Restaurant',
                'address': '6 South Market Street',
                'lat': 12.9660, 'lng': 77.5965,
                'food': 'Vegetable Biryani & Salad Meals',
                'category': 'Cooked Meals',
                'qty': 10,
                'storage': 'Insulated Warm Container'
            },
            {
                'username': 'tiffin_express',
                'name': 'Tiffin Express Kitchen [Demo]',
                'type': 'Restaurant',
                'address': '29 West Ring Road',
                'lat': 12.9745, 'lng': 77.5895,
                'food': 'South Indian Meals (Rice, Sambar, Poriyal)',
                'category': 'Cooked Meals',
                'qty': 13,
                'storage': 'Insulated Warm Container'
            },

            # 2 HOSTEL MESSES
            {
                'username': 'hostel_block_a',
                'name': 'Hostel Block A Student Mess [Demo]',
                'type': 'Hostel Mess',
                'address': 'Men Hostel Quadrangle, Campus West',
                'lat': 12.9710, 'lng': 77.5880,
                'food': 'Evening Dinner Buffet (Rice, Roti, Rajma)',
                'category': 'Hostel Mess Food',
                'qty': 15,
                'storage': 'Insulated Warm Container'
            },
            {
                'username': 'north_hall_dining',
                'name': 'North Hall Student Dining [Demo]',
                'type': 'Hostel Mess',
                'address': 'North Residential Hall Dining Hall',
                'lat': 12.9780, 'lng': 77.5910,
                'food': 'Nutritious Student Mess Dinner Surplus',
                'category': 'Hostel Mess Food',
                'qty': 15,
                'storage': 'Insulated Warm Container'
            }
        ]

        total_sample_meals = sum(p['qty'] for p in providers_spec)
        print(f"Total potential surplus meals across {len(providers_spec)} providers: {total_sample_meals} meals.")

        created_donations = []
        for idx, spec in enumerate(providers_spec):
            # Create user
            donor_user = User(
                username=spec['username'],
                email=f"{spec['username']}@foodbridge.demo",
                role='donor',
                organization_name=spec['name'],
                donor_type=spec['type'],
                phone=f'+91 98000 000{idx+10:02d}',
                address=spec['address'],
                latitude=spec['lat'],
                longitude=spec['lng']
            )
            donor_user.set_password('password123')
            db.session.add(donor_user)
            db.session.flush()

            # Create realistic donation:
            # 5-15 meals, deadline 2.5 to 4 hours in the future
            deadline = now + timedelta(hours=3, minutes=(idx * 8) % 45)
            prep = now - timedelta(hours=1, minutes=(idx * 5) % 30)

            donation = FoodDonation(
                donor_id=donor_user.id,
                food_name=spec['food'],
                category=spec['category'],
                meal_quantity=spec['qty'],
                prep_time=prep,
                pickup_deadline=deadline,
                expiry_time=deadline + timedelta(hours=2),
                storage_type=spec['storage'],
                allergens='Contains gluten; vegetarian',
                safety_notes='Prepared in clean certified commercial kitchen. Kept in food-grade covered trays.',
                location_name=spec['name'],
                address=spec['address'],
                latitude=spec['lat'],
                longitude=spec['lng'],
                status='available'
            )
            db.session.add(donation)
            created_donations.append(donation)

        db.session.flush()

        # ==========================================
        # 4. CREATE DEMO INITIAL OPTIMIZED COLLECTION PLAN
        # Aggregate 6 locations (~70 meals) to show an active route ready for pickup!
        # Remaining 9 locations remain available so the evaluator can test creating NEW plans!
        # ==========================================
        initial_batch = created_donations[:6]  # 6 donors, ~60 meals
        batch_meals = sum(d.meal_quantity for d in initial_batch)

        stops_payload = [
            {
                'donation_id': d.id,
                'name': d.location_name,
                'address': d.address,
                'latitude': d.latitude,
                'longitude': d.longitude,
                'meal_quantity': d.meal_quantity,
                'deadline_dt': d.pickup_deadline,
                'deadline': d.pickup_deadline.strftime('%H:%M')
            } for d in initial_batch
        ]

        ngo_loc = {
            'name': ngo_user.organization_name,
            'address': ngo_user.address,
            'latitude': ngo_user.latitude,
            'longitude': ngo_user.longitude
        }

        # Calculate multi-stop route
        route_calc = optimize_collection_route(stops_payload, ngo_loc)

        active_plan = CollectionPlan(
            plan_code='FB-PLAN-ACTIVE-01',
            ngo_id=ngo_user.id,
            volunteer_id=volunteer_objs[0].id,  # Assigned to Alex
            status='assigned',
            total_meals=batch_meals,
            total_distance_km=route_calc['total_distance_km'],
            baseline_distance_km=route_calc['baseline_distance_km'],
            distance_saved_km=route_calc['distance_saved_km'],
            distance_saved_pct=route_calc['savings_percentage'],
            co2_saved_kg=route_calc['co2_saved_kg'],
            estimated_duration_min=route_calc['estimated_duration_min'],
            route_data_json=json.dumps(route_calc, default=str),
            notes="Demonstration Multi-Stop Batch Route ready for volunteer pickup."
        )
        db.session.add(active_plan)
        db.session.flush()

        # Create stops and mark these 6 donations as 'assigned'
        for item in route_calc['ordered_stops']:
            matching_don = next(d for d in initial_batch if d.id == item['donation_id'])
            matching_don.status = 'assigned'

            stop = CollectionStop(
                plan_id=active_plan.id,
                donation_id=matching_don.id,
                stop_sequence=item['stop_sequence'],
                location_name=item['name'],
                address=item['address'],
                latitude=item['latitude'],
                longitude=item['longitude'],
                meal_quantity=item['meal_quantity'],
                status='pending'
            )
            db.session.add(stop)

        # ==========================================
        # 5. CREATE A COMPLETED HISTORICAL PLAN FOR IMPACT CHARTS
        # ==========================================
        past_plan = CollectionPlan(
            plan_code='FB-PLAN-COMPLETED-YESTERDAY',
            ngo_id=ngo_user.id,
            volunteer_id=volunteer_objs[1].id,  # Priya
            status='completed',
            total_meals=78,
            total_distance_km=7.4,
            baseline_distance_km=26.8,
            distance_saved_km=19.4,
            distance_saved_pct=72.4,
            co2_saved_kg=4.9,
            estimated_duration_min=42,
            notes="Yesterday's evening collection batch successfully delivered to Hope NGO.",
            created_at=now - timedelta(days=1, hours=2),
            completed_at=now - timedelta(days=1)
        )
        db.session.add(past_plan)
        db.session.flush()

        delivery_record = Delivery(
            plan_id=past_plan.id,
            volunteer_id=volunteer_objs[1].id,
            ngo_id=ngo_user.id,
            meals_delivered=78,
            delivered_at=now - timedelta(days=1),
            confirmed_by_ngo=True,
            confirmed_at=now - timedelta(days=1, minutes=-15),
            recipient_name='Sister Mary (Kitchen Supervisor)',
            safety_condition='Verified Fresh & Safe - Hot Food Received at 65°C',
            notes='All 78 meals inspected and distributed to families at the community kitchen.'
        )
        db.session.add(delivery_record)

        # Impact record
        impact = ImpactRecord(
            date=(now - timedelta(days=1)).date(),
            meals_rescued=78,
            distance_saved_km=19.4,
            co2_avoided_kg=4.9,
            fuel_saved_liters=2.1,
            active_donors=15,
            participating_ngos=1
        )
        db.session.add(impact)

        db.session.commit()
        print("Database seeding completed successfully!")
        print("="*60)
        print("DEMO CREDENTIALS:")
        print("1. NGO Admin:       Username: hope_ngo        Password: password123")
        print("2. Volunteer:       Username: alex_volunteer  Password: password123")
        print("3. Bakery Donor:    Username: sunrise_bakes   Password: password123")
        print("4. Restaurant Donor: Username: college_curry   Password: password123")
        print("5. Hostel Mess Donor: Username: hostel_block_a Password: password123")
        print("="*60)

if __name__ == '__main__':
    seed_database()
