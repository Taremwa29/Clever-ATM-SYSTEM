from django.db import models

# Create your models here.
class Profile(models.Model):
    #CharField - Store short text
    #PositiveIntegerField - stores positive
    #IntegerField - Stores numbers
    #File or media field - store files
    #datetimefiled - Store Dates
    #json - Store Json 
    #ForiegnField - store information from another table
    #OnetoOne field - stores one to one relationship between two values
    #One to Many field - stores relations of one object to many instances or rows in this particular table

    user = models.ForeignKey("auth.User", on_delete=models.CASCADE)
    nin = models.CharField(max_length=12, unique=True, blank=True, null=True)
    dob = models.DateField(blank=False, null=False)
    profile_pic = models.ImageField(upload_to="media/profile_pics")
    
    def __str__(self):
        return f"{self.user}"