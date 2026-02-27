from django.shortcuts import render 
from .models import Student 
 
def enroll(request): 
    submitted = False
    
    if request.method == "POST": 
        firstname = request.POST.get("firstname", "").strip() 
        lastname = request.POST.get("lastname", "").strip() 
        age = request.POST.get("age", "").strip() 
        gender = request.POST.get("gender", "").strip() 
 
        # Save to database
        Student.objects.create( 
            firstname=firstname,  
            lastname=lastname,    
            age=int(age) if age else 0, 
            gender=gender         
        ) 
        submitted = True # Flag to show a quick "Success" toast if you want
 
    # Grab ALL students from the database, ordered by the newest first
    all_students = Student.objects.all().order_by('-created_at')

    # Send the students list to the HTML template
    context = { 
        "submitted": submitted,
        "students": all_students,
    } 
    return render(request, "enroll.html", context)