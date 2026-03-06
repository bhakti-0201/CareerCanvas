from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Profile(models.Model):
    userid = models.CharField(max_length=50)
    name = models.CharField(max_length=100)
    objective = models.TextField()
    address = models.CharField(max_length=200)
    phoneno = models.CharField(max_length=12)
    email = models.EmailField(max_length=100)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    university1 = models.CharField(max_length=100, blank=True, null=True)
    degree1 = models.CharField(max_length=50, blank=True, null=True)
    stream1 = models.CharField(max_length=100, blank=True, null=True)
    currentYear1 = models.CharField(max_length=50, blank=True, null=True)
    univStartingYear1 = models.CharField(max_length=20, blank=True, null=True)
    univPassingYear1 = models.CharField(max_length=20, blank=True, null=True)
    univResult1 = models.CharField(max_length=20, blank=True, null=True)
    university2 = models.CharField(max_length=100, blank=True, null=True)
    degree2 = models.CharField(max_length=50, blank=True, null=True)
    stream2 = models.CharField(max_length=100, blank=True, null=True)
    currentYear2 = models.CharField(max_length=50, blank=True, null=True)
    univStartingYear2 = models.CharField(max_length=20, blank=True, null=True)
    univPassingYear2 = models.CharField(max_length=20, blank=True, null=True)
    univResult2 = models.CharField(max_length=20, blank=True, null=True)
    intermediateSchool = models.CharField(max_length=100, blank=True, null=True)
    intermediateSubjects = models.CharField(max_length=100, blank=True, null=True)
    intermediateStartingYear = models.CharField(max_length=20, blank=True, null=True)
    intermediatePassingYear = models.CharField(max_length=20, blank=True, null=True)
    intermediateMarks = models.CharField(max_length=15, blank=True, null=True)
    highSchool = models.CharField(max_length=100, blank=True, null=True)
    highSchoolSubjects = models.CharField(max_length=100, blank=True, null=True)
    highSchoolStartingYear = models.CharField(max_length=20, blank=True, null=True)
    highSchoolPassingYear = models.CharField(max_length=20, blank=True, null=True)
    highSchoolMarks = models.CharField(max_length=20, blank=True, null=True)
    jobTitle1 = models.CharField(max_length=100, blank=True, null=True)
    jobStartDate1 = models.CharField(max_length=20, blank=True, null=True)
    jobEndDate1 = models.CharField(max_length=20, blank=True, null=True)
    jobDescription1 = models.TextField(blank=True, null=True)
    jobTitle2 = models.CharField(max_length=100, blank=True, null=True)
    jobStartDate2 = models.CharField(max_length=20, blank=True, null=True)
    jobEndDate2 = models.CharField(max_length=20, blank=True, null=True)
    jobDescription2 = models.TextField(blank=True, null=True)
    jobTitle3 = models.CharField(max_length=100, blank=True, null=True)
    jobStartDate3 = models.CharField(max_length=20, blank=True, null=True)
    jobEndDate3 = models.CharField(max_length=20, blank=True, null=True)
    jobDescription3 = models.TextField(blank=True, null=True)
    jobTitle4 = models.CharField(max_length=100, blank=True, null=True)
    jobStartDate4 = models.CharField(max_length=20, blank=True, null=True)
    jobEndDate4 = models.CharField(max_length=20, blank=True, null=True)
    jobDescription4 = models.TextField(blank=True, null=True)
    jobTitle5 = models.CharField(max_length=100, blank=True, null=True)
    jobStartDate5 = models.CharField(max_length=20, blank=True, null=True)
    jobEndDate5 = models.CharField(max_length=20, blank=True, null=True)
    jobDescription5 = models.TextField(blank=True, null=True)
    projectTitle1 = models.CharField(max_length=100, blank=True, null=True)
    projectStartDate1 = models.CharField(max_length=20, blank=True, null=True)
    projectEndDate1 = models.CharField(max_length=20, blank=True, null=True)
    projectDescription1 = models.TextField(blank=True, null=True)
    projectTitle2 = models.CharField(max_length=100, blank=True, null=True)
    projectStartDate2 = models.CharField(max_length=20, blank=True, null=True)
    projectEndDate2 = models.CharField(max_length=20, blank=True, null=True)
    projectDescription2 = models.TextField(blank=True, null=True)
    projectTitle3 = models.CharField(max_length=100, blank=True, null=True)
    projectStartDate3 = models.CharField(max_length=20, blank=True, null=True)
    projectEndDate3 = models.CharField(max_length=20, blank=True, null=True)
    projectDescription3 = models.TextField(blank=True, null=True)
    projectTitle4 = models.CharField(max_length=100, blank=True, null=True)
    projectStartDate4 = models.CharField(max_length=20, blank=True, null=True)
    projectEndDate4 = models.CharField(max_length=20, blank=True, null=True)
    projectDescription4 = models.TextField(blank=True, null=True)
    projectTitle5 = models.CharField(max_length=100, blank=True, null=True)
    projectStartDate5 = models.CharField(max_length=20, blank=True, null=True)
    projectEndDate5 = models.CharField(max_length=20, blank=True, null=True)
    projectDescription5 = models.TextField(blank=True, null=True)

    skillDetail = models.TextField()
    languageDetail = models.TextField()   
    areaOfInterest = models.CharField(max_length=200, blank=True)
    extracurricularDetail = models.CharField(max_length=200, blank=True,null=True)    

class Contact(models.Model):
    name = models.CharField(max_length=60)
    email = models.EmailField()
    phoneno = models.CharField(max_length=12)
    msg = models.TextField()

    def __str__(self):
        return self.name


class resumeTemplate(models.Model):
    id = models.AutoField(primary_key=True)
    is_premium = models.BooleanField(default=False)
    price = models.DecimalField(max_digits=8, decimal_places=2,default=0)
    description = models.TextField(default="This is a template")


    def __str__(self):
        return f"Template ID: {self.id}"


class Order(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    template_id = models.IntegerField()
    status = models.BooleanField(default=False)

    def __str__(self):
        return f"Order {self.id} - User: {self.user.username}"
    


