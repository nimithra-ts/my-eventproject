from django.shortcuts import render, redirect, HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import *
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required


def index(request):
    return render(request, "Index.html")

def register_student(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        admission_no = request.POST.get('admission_no')
        department = request.POST.get('department')
        year = request.POST.get('year')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('register_student')
        user = User.objects.create_user(username=username, password=password, email=email)
        StudentProfile.objects.create(
            user=user,
            admission_no=admission_no,
            department=department,
            year=year
        )
        messages.success(request, "Student registered successfully!")
        return redirect('login')

    return render(request, 'register_student.html')


# ---------------- Teacher Registration ----------------
def register_teacher(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        employee_id = request.POST.get('staff_id')
        department = request.POST.get('department')
        designation = request.POST.get('designation')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('register_teacher')

        user = User.objects.create_user(username=username, password=password)
        TeacherProfile.objects.create(
            user=user,
            employee_id=employee_id,
            department=department,
            designation=designation
        )
        messages.success(request, "Teacher registered successfully!")
        return redirect('login')

    return render(request, 'register_teacher.html')

def register_parent(request):
    students = StudentProfile.objects.all()  #
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        student_id = request.POST.get('student') 
        phone = request.POST.get('phone')
        relationship = request.POST.get('relationship')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('register_parent')

        user = User.objects.create_user(username=username, password=password, email=email)
        student = StudentProfile.objects.get(id=student_id)
        ParentProfile.objects.create(
            user=user,
            student=student,
            phone=phone,
            relationship=relationship
        )
        messages.success(request, "Parent registered successfully!")
        return redirect('login')

    return render(request, 'register_parent.html', {'students': students})


def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username").strip()
        password = request.POST.get("password").strip()

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.is_superuser or hasattr(user, "adminprofile"):
                return redirect("admin_dashboard")
            elif hasattr(user, "studentprofile"):
                return redirect("student_dashboard")
            elif hasattr(user, "teacherprofile"):
                return redirect("teacher_dashboard")
            elif hasattr(user, "parentprofile"):
                return redirect("parent_dashboard")
            else:
                messages.error(request, "User has no profile assigned.")
                logout(request)
                return redirect("login")
        else:
            messages.error(request, f"Invalid username or password for {username}")
            return redirect("login")

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect('login')



@login_required(login_url='login')
def student_dashboard(request):
    return render(request, "Student_dashboard.html")

@login_required(login_url='login')
def teacher_dashboard(request):
    return render(request, "Teacher_dashboard.html")

@login_required(login_url='login')
def parent_dashboard(request):
    return render(request, "Parent_dashboard.html")



def logout_page(request):
    logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect("login")


def create_event(request):
    if request.method == "POST":
        EventMain.objects.create(
            event_name=request.POST.get("event_name"),
            event_type=request.POST.get("event_type"),
            organizing_department=request.POST.get("organizing_department"),
            event_date=request.POST.get("event_date"),
            event_time=request.POST.get("event_time"),
            duration=request.POST.get("duration"),
            venue=request.POST.get("venue"),
            coordinators=request.POST.get("coordinators"),
            participant_groups=request.POST.get("participant_groups"),
            registration_required=request.POST.get("registration_required") == "True",
            equipment_needed=request.POST.get("equipment_needed"),
        )
        return redirect("admin_dashboard")  

    return render(request, "Create_event.html")



def browse_view(request):
    events = EventMain.objects.filter(status="Approved").order_by('event_date')
    return render(request, 'browse_events.html', {'events': events})

def student_register(request, event_id):
    event = get_object_or_404(EventMain, id=event_id)
    
   
    if request.user.is_authenticated and hasattr(request.user, 'studentprofile'):
        student_profile = request.user.studentprofile
        if request.method == "POST":
        
            if Registration.objects.filter(event=event, user=request.user).exists():
                messages.warning(request, "You are already registered for this event.")
                return redirect('browse')

            Registration.objects.create(
                event=event,
                user=request.user
               
            )
            messages.success(request, f"Successfully registered for {event.event_name}!")
            return redirect('browse')
        
        return render(request, "event_register.html", {"event": event})
    else:
 
        messages.error(request, "You must be logged in as a student to register.")
        return redirect('login')

@login_required(login_url='login')
def feedback_page(request):
    attended_events = Registration.objects.filter(user=request.user)

    return render(request, "student_feedback.html", {
        "attended_events": attended_events
    })

@login_required(login_url='login')
def submit_feedback(request, event_id):
    if request.method == "POST":
        event = get_object_or_404(EventMain, id=event_id)
        rating = request.POST.get("rating")
        comment = request.POST.get("feedback")

        Feedback.objects.create(
            event=event,
            user=request.user,
            rating=rating,
            comment=comment
        )
        messages.success(request, "Thank you for your feedback!")
    return redirect("student_feedback")

@login_required(login_url='login')
def my_reg(request):
  
    registrations = Registration.objects.filter(user=request.user).select_related('event')
    return render(request, 'my_reg.html', {'schedules': registrations})


def approve_event(request, event_id):
    event = get_object_or_404(EventMain, id=event_id)
    event.status = "Approved"
    event.save()

    messages.success(request, f"{event.name} has been approved.")
    return redirect("admin_dashboard")


def admin_manage(request):
    events = EventMain.objects.all().order_by("-event_date")
    return render(request, "admin_manage.html", {"events": events})

@login_required(login_url='login')
def edit_event(request, event_id):
    event = get_object_or_404(EventMain, id=event_id)
    if request.method == "POST":
        event.event_name = request.POST.get("event_name")
        event.event_type = request.POST.get("event_type")
        event.organizing_department = request.POST.get("organizing_department")
        event.event_date = request.POST.get("event_date")
        event.event_time = request.POST.get("event_time")
        event.duration = request.POST.get("duration")
        event.venue = request.POST.get("venue")
        event.coordinators = request.POST.get("coordinators")
        event.participant_groups = request.POST.get("participant_groups")
        event.registration_required = request.POST.get("registration_required") == "True"
        event.equipment_needed = request.POST.get("equipment_needed")
        event.save()
        messages.success(request, f"{event.event_name} updated successfully.")
        return redirect("admin_manage")
    
    return render(request, "edit_event.html", {"event": event})

@login_required(login_url='login')
def delete_event(request, event_id):
    event = get_object_or_404(EventMain, id=event_id)
    event.delete()
    messages.success(request, "Event deleted successfully.")
    return redirect("admin_manage")

@login_required(login_url='login')
def view_registrations(request, event_id):
    event = get_object_or_404(EventMain, id=event_id)
    registrations = Registration.objects.filter(event=event).select_related('user')
    return render(request, "admin_registrations.html", {"event": event, "registrations": registrations})

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from .models import Venue, EventMain, VenueAllocation


def admin_required(view_func):
    return user_passes_test(lambda user: user.is_staff)(view_func)



def venue_allocation_page(request):

   
    if request.method == "POST":
        name = request.POST.get("venue_name")
        capacity = request.POST.get("capacity")
        location = request.POST.get("location")

        Venue.objects.create(
            name=name,
            capacity=capacity,
            location=location
        )

        messages.success(request, "Venue added successfully.")
        return redirect("venue_allocation")

   
    venues = Venue.objects.all().order_by("name")

  
    allocations = VenueAllocation.objects.select_related("event", "venue", "allocated_by")

    return render(request, "admin_venue.html", {
        "venues": venues,
        "allocations": allocations
    })



def edit_venue(request, venue_id):

    venue = get_object_or_404(Venue, id=venue_id)

    if request.method == "POST":
        venue.name = request.POST.get("venue_name")
        venue.capacity = request.POST.get("capacity")
        venue.location = request.POST.get("location")
        venue.save()

        messages.success(request, "Venue updated successfully.")
        return redirect("venue_allocation")

    return render(request, "edit_venue.html", {"venue": venue})



def delete_venue(request, venue_id):
    venue = get_object_or_404(Venue, id=venue_id)
    venue.delete()
    messages.success(request, "Venue deleted successfully.")
    return redirect("venue_allocation")
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from .models import Resource, ResourceAllocation, EventMain


def admin_required(view_func):
    return user_passes_test(lambda user: user.is_staff)(view_func)



def resource_allocation_page(request):
    if request.method == "POST":
        name = request.POST.get("resource_name")
        qty = request.POST.get("total_quantity")

        Resource.objects.create(
            name=name,
            total_quantity=qty
        )

        messages.success(request, "Resource added successfully.")
        return redirect("resource_allocation")

    
    resources = Resource.objects.all().order_by("name")

    allocations = ResourceAllocation.objects.select_related(
        "event", "resource", "allocated_by"
    )

    return render(request, "admin_resources.html", {
        "resources": resources,
        "allocations": allocations
    })



def edit_resource(request, resource_id):

    resource = get_object_or_404(Resource, id=resource_id)
    if request.method == "POST":
        resource.name = request.POST.get("resource_name")
        resource.total_quantity = request.POST.get("total_quantity")
        resource.save()
        messages.success(request, "Resource updated successfully.")
        return redirect("resource_allocation")
    return render(request, "admin/edit_resource.html", {"resource": resource})




def delete_resource(request, resource_id):
    resource = get_object_or_404(Resource, id=resource_id)
    resource.delete()
    messages.success(request, "Resource deleted successfully.")
    return redirect("resource_allocation")


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django.utils import timezone
from .models import EventMain, Registration



def admin_required(view_func):
    return user_passes_test(lambda user: user.is_staff)(view_func)



@login_required(login_url='login')
def admin_dashboard(request):

    today = timezone.now().date()

    total_events = EventMain.objects.count()
    upcoming_events = EventMain.objects.filter(event_date__gt=today).count()
    total_registrations = Registration.objects.count()
    pending_approvals = EventMain.objects.filter(status="Pending").count()

    
    pending_events = EventMain.objects.filter(status="Pending")


    upcoming_event_list = EventMain.objects.filter(
        event_date__gte=today,
        status="Approved"
    ).order_by("event_date")[:5]

    context = {
        "total_events": total_events,
        "upcoming_events": upcoming_events,
        "total_registrations": total_registrations,
        "pending_approvals": pending_approvals,
        "pending_events": pending_events,
        "upcoming_event_list": upcoming_event_list,
    }

    return render(request, "Admin_dashboard.html", context)



def approve_event(request, event_id):
    event = get_object_or_404(EventMain, id=event_id)
    event.status = "Approved"
    event.save()
    messages.success(request, f"{event.event_name} has been approved.")
    return redirect("admin_dashboard")



def reject_event(request, event_id):
    event = get_object_or_404(EventMain, id=event_id)
    event.status = "Rejected"
    event.save()
    messages.error(request, f"{event.event_name} has been rejected.")
    return redirect("admin_dashboard")

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import EventMain, EventMaterial



def teacher_upload_material(request):
    
    teacher_name = request.user.get_full_name()

    events = EventMain.objects.filter(
        coordinators__icontains=teacher_name 
    )

    if request.method == "POST":
        event_id = request.POST.get("event_id")
        title = request.POST.get("title")
        file = request.FILES.get("file")

        if not file:
            messages.error(request, "Please upload a file.")
            return redirect("teacher_upload_material")

        event = get_object_or_404(EventMain, id=event_id)

        EventMaterial.objects.create(
            event=event,
            title=title,
            file=file,
        )

        messages.success(request, "Material uploaded successfully.")
        return redirect("teacher_upload_material")
  
    materials = EventMaterial.objects.filter(event__in=events)

    return render(request, "teacher_upload_material.html", {
        "events": events,
        "materials": materials,
    })

def teacher_delete_material(request, material_id):
    material = get_object_or_404(EventMaterial, id=material_id)
    material.delete()
    messages.success(request, "Material deleted successfully.")
    return redirect("teacher_upload_material")



