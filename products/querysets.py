from django.db import models

class ActiveQuerySet(models.QuerySet):
    
    def active(self):
        return self.filter(is_active=True)
    

class ProductQuerySet(models.QuerySet):

    def public(self):
        return self.filter(is_published=True,is_active=True,category__is_active=True,brand__is_active=True)
    
    def featured(self):
        return self.public().filter(is_featured=True).order_by("-published_at")