from django.db import models

class Tournament(models.Model):
    name = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Team(models.Model):
    # --- Tambahkan Pilihan Grup ---
    GROUP_CHOICES = (
        ('A', 'Grup A'),
        ('B', 'Grup B'),
        ('C', 'Grup C'),
        ('D', 'Grup D'),
    )

    name = models.CharField(max_length=100)
    # Tambahkan field group di sini
    group = models.CharField(max_length=1, choices=GROUP_CHOICES, default='A') 
    
    logo = models.ImageField(upload_to='team_logos/', blank=True)
    contact_person = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} (Grup {self.group})"

class Match(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Belum Mulai'),
        ('live', 'Sedang Berlangsung'),
        ('finished', 'Selesai'),
    )

    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE)
    home_team = models.ForeignKey(Team, related_name='home_matches', on_delete=models.CASCADE)
    away_team = models.ForeignKey(Team, related_name='away_matches', on_delete=models.CASCADE)
    home_score = models.IntegerField(default=0)
    away_score = models.IntegerField(default=0)
    match_time = models.DateTimeField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    last_update = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.home_team} vs {self.away_team}"

class Standing(models.Model):
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    points = models.IntegerField(default=0)
    played = models.IntegerField(default=0)
    won = models.IntegerField(default=0)
    drawn = models.IntegerField(default=0)
    lost = models.IntegerField(default=0)
    goals_for = models.IntegerField(default=0)
    goals_against = models.IntegerField(default=0)
    goal_difference = models.IntegerField(default=0)

    class Meta:
        ordering = ['-points', '-goal_difference', '-goals_for']