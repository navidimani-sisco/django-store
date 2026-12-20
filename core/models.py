from django.db import models

# Create your models here.

from django.db import models

class SiteSetting(models.Model):
    id = models.PositiveSmallIntegerField(
        primary_key=True,
        default=1,
        editable=False
    )
    site_name = models.CharField(max_length=150)
    site_slogan = models.CharField(max_length=250, blank=True)

    logo = models.ImageField(
        upload_to='site/',
        blank=True
    )

    favicon = models.ImageField(
        upload_to='site/',
        blank=True
    )

    primary_color = models.CharField(
        max_length=7,
        default='#6750A4'
    )

    secondary_color = models.CharField(
        max_length=7,
        default='#625B71'
    )

    font_family = models.CharField(
        max_length=100,
        default='Vazirmatn'
    )

    def __str__(self):
        return self.site_name
    
    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(pk=1),
                name='single_site_setting'
            )
        ]
        