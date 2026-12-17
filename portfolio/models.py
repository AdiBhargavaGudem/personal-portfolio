from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=180, help_text="Example: AI & ML Student | Aspiring Software Developer")
    tagline = models.CharField(max_length=220, blank=True)
    about = models.TextField()
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=120, blank=True)
    profile_photo = models.ImageField(upload_to="profile/", blank=True, null=True)
    resume = models.FileField(upload_to="resume/", blank=True, null=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.name

class Skill(models.Model):
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=80, blank=True, help_text="Example: Programming, Frontend, Tools")
    proficiency = models.PositiveSmallIntegerField(default=60, help_text="Enter a value from 0 to 100")
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=140)
    description = models.TextField()
    tech_stack = models.CharField(max_length=250, blank=True, help_text="Separate technologies with commas")
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    live_url = models.URLField(blank=True)
    source_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-featured", "-created_at"]

    def __str__(self):
        return self.title

class Education(models.Model):
    institution = models.CharField(max_length=180)
    qualification = models.CharField(max_length=180)
    field_of_study = models.CharField(max_length=180, blank=True)
    start_year = models.CharField(max_length=20, blank=True)
    end_year = models.CharField(max_length=20, blank=True)
    details = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-end_year"]

    def __str__(self):
        return f"{self.qualification} - {self.institution}"

class Experience(models.Model):
    role = models.CharField(max_length=140)
    organization = models.CharField(max_length=180)
    start_date = models.CharField(max_length=40, blank=True)
    end_date = models.CharField(max_length=40, blank=True)
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order"]

    def __str__(self):
        return f"{self.role} - {self.organization}"

class SocialLink(models.Model):
    platform = models.CharField(max_length=60)
    url = models.URLField()
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order"]

    def __str__(self):
        return self.platform

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject or 'Message'}"
