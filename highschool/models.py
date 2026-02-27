from django.db import models 
 
class Student(models.Model): 
    GENDER_CHOICES = [ 
        ('male', 'Male'),      
        ('female', 'Female'),  
        ('other', 'Other'),    
    ] 
 
    firstname = models.CharField(max_length=100) 
    lastname = models.CharField(max_length=100) 
    age = models.IntegerField()  
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES) 
    created_at = models.DateTimeField(auto_now_add=True) 
 
    