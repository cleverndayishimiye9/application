from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=100, default="bi-briefcase")



    def __str__(self):
        return self.name
    



class Job(models.Model):
    JOB_TYPES = [
        ('Full-time', 'Full-time'),
        ('Part-time', 'Part-time'),
        ('Internship', 'Internship'),
        ('Contract', 'contract')

    ]

    title = models.CharField(max_length=200)
    company = models.CharField(max_length=150)
    location = models.CharField(max_length=150)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    image  = models.ImageField(upload_to="jobs/")
    job_type = models.CharField(max_length=20, choices=JOB_TYPES)
    description = models.CharField()
    post_date = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, related_name="jobs", null=True, blank=True)

    def __str__(self):
        return self.title



                    


    

    



