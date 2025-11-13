from django.db import models

# Create your models here.
class Sensor(models.Model):
    rating=models.CharField(max_length=50)    
    certify=models.CharField(max_length=200)
    def __str__(self):
        return f'{self.certify}' 
class Director(models.Model):
    name=models.CharField(max_length=250) 
    def __str__(self):
        return f'{self.name}'  

class Actor(models.Model):
    name=models.CharField(max_length=250) 
    def __str__(self):
        return f'{self.name}'     

class Movie_info(models.Model):
    title=models.CharField(max_length=250)
    year=models.IntegerField(null=True)
    summary=models.TextField()
    poster=models.ImageField(upload_to='images/',null=True)
    sensor_details=models.OneToOneField(Sensor,on_delete=models.SET_NULL,related_name='movie_sensor',null=True)
    director=models.ForeignKey(Director,on_delete=models.CASCADE,related_name='direcor_movie',null=True)
    actor=models.ManyToManyField(Actor,related_name='actor_movie',null=True)

    def __str__(self):
        return f'{self.title}'



