from django.db import models
from django.contrib.auth.models import User



# Department Table
class Department(models.Model):
    name = models.CharField(max_length=150)



# Event Type Table
class EventType(models.Model):
    name = models.CharField(max_length=150)

   

# Venue Table
class Venue(models.Model):
    name = models.CharField(max_length=150)
    capacity = models.IntegerField()
    location = models.CharField(max_length=200)
    is_available = models.BooleanField(default=True)


# Resource Table
class Resource(models.Model):
    name = models.CharField(max_length=150)
    quantity = models.IntegerField()


class EventMain(models.Model):
    EVENT_TYPES = [
        ('workshop', 'Workshop'),
        ('seminar', 'Seminar'),
        ('cultural', 'Cultural Fest'),
        ('sports', 'Sports Event'),
        ('club', 'Club Event'),
        ('exam', 'Exam Related'),
    ]

    PARTICIPANT_GROUPS = [
        ('students', 'Students'),
        ('teachers', 'Teachers'),
        ('parents', 'Parents'),
    ]

    event_name = models.CharField(max_length=255)
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES)
    organizing_department = models.CharField(max_length=100)
    event_date = models.DateField()
    event_time = models.TimeField()
    duration = models.CharField(max_length=50)
    venue = models.CharField(max_length=150)

    coordinators = models.TextField(help_text="Comma-separated staff names")
    participant_groups = models.CharField(max_length=100)

    registration_required = models.BooleanField(default=False)
    equipment_needed = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=20, default='Pending')

   

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


# Event Coordinator Table
class EventCoordinator(models.Model):
    event = models.ForeignKey(EventMain, on_delete=models.CASCADE)
    coordinator = models.ForeignKey(User, on_delete=models.CASCADE)

 


# Event Resource Table
class EventResource(models.Model):
    event = models.ForeignKey(EventMain, on_delete=models.CASCADE)
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE)
    quantity_needed = models.IntegerField()



# Allowed Participants Table
class EventParticipant(models.Model):
    event = models.ForeignKey(EventMain, on_delete=models.CASCADE)
    group = models.CharField(max_length=20)  # student / teacher / parent



# Registration Table
class Registration(models.Model):
    event = models.ForeignKey(EventMain, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    registered_on = models.DateTimeField(auto_now_add=True)

   


# Notification Table
class Notification(models.Model):
    event = models.ForeignKey(EventMain, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    status = models.CharField(max_length=20, default='pending')
    time = models.DateTimeField(auto_now_add=True)

    

# Feedback Table
class Feedback(models.Model):
    event = models.ForeignKey(EventMain, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField(blank=True)
    time = models.DateTimeField(auto_now_add=True)

class EventMaterial(models.Model):
    event = models.ForeignKey(EventMain, on_delete=models.CASCADE, related_name="materials")
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    file = models.FileField(upload_to="event_materials/")
    uploaded_by = models.ForeignKey(
        'auth.User', on_delete=models.SET_NULL, null=True, blank=True
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)


# Student Profile
class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    admission_no = models.CharField(max_length=20)
    department = models.CharField(max_length=50)
    year = models.CharField(max_length=10)

   

# Teacher Profile
class TeacherProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    employee_id = models.CharField(max_length=20)
    department = models.CharField(max_length=50)
    designation = models.CharField(max_length=50)

   

# Admin Profile
class AdminProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    admin_id = models.CharField(max_length=20)
    role = models.CharField(max_length=50)

  
# Parent Profile
class ParentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    relationship = models.CharField(max_length=50)  # e.g., Father, Mother, Guardian

class Venue(models.Model):
    name = models.CharField(max_length=255)
    capacity = models.PositiveIntegerField()
    location = models.CharField(max_length=255)


class VenueAllocation(models.Model):
    event = models.ForeignKey(EventMain, on_delete=models.CASCADE)
    venue = models.ForeignKey(Venue, on_delete=models.CASCADE)
    allocated_by = models.ForeignKey(User, on_delete=models.CASCADE)
    allocated_at = models.DateTimeField(auto_now_add=True)


class ResourceAllocation(models.Model):
    event = models.ForeignKey(EventMain, on_delete=models.CASCADE)
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    allocated_by = models.ForeignKey(User, on_delete=models.CASCADE)
    allocated_at = models.DateTimeField(auto_now_add=True)