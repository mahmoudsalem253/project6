from django.db import models

# Create your models here.
class profile(models.Model):
    name=models.CharField(max_length=100,blank=False)
    age=models.IntegerField()
    image = models.ImageField(upload_to="profile_images/", blank=True, null=True)
    def __str__(self):
        return self.name
    
    class Meta :
        verbose_name='zaghlool'
        ordering=['name']