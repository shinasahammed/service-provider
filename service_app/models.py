from django.db import models

# Create your models here.
class Login(models.Model):
    log_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=20)
    password = models.TextField()
    role = models.CharField(max_length=15)
    approval_status = models.CharField(max_length=15,null=True,blank=True)
    class Meta:
        db_table = 'tb_Login'

class State(models.Model):
    state_id=models.AutoField(primary_key=True)
    state=models.CharField(max_length=50)
    class Meta:
        db_table='tb_State'

class District(models.Model):
    district_id=models.AutoField(primary_key=True)
    state = models.ForeignKey(State, on_delete=models.CASCADE,null=True)
    district=models.CharField(max_length=50)
    class Meta:
        db_table='tb_District'

class User_register(models.Model):
    u_id = models.AutoField(primary_key=True)
    log =  models.ForeignKey(Login,on_delete=models.CASCADE)
    name = models.CharField(max_length=30)
    email = models.CharField(max_length=40)
    contact_number = models.BigIntegerField()
    address = models.TextField()
    class Meta:
        db_table = 'tb_User_register'

class Services(models.Model):
    s_id = models.AutoField(primary_key=True)
    service_name = models.CharField(max_length=60)
    image = models.TextField()
    description = models.TextField()
    class Meta:
        db_table = 'tb_Services'

class Service_provider(models.Model):
    sp_id = models.AutoField(primary_key=True)
    log =  models.ForeignKey(Login,on_delete=models.CASCADE)
    district =  models.ForeignKey(District,on_delete=models.SET_NULL,null=True,blank=True)
    service = models.ForeignKey(Services,on_delete=models.SET_NULL,null=True,blank=True)
    name = models.CharField(max_length=30)
    email = models.CharField(max_length=40)
    contact_number = models.BigIntegerField()
    place = models.CharField(max_length=50)
    address = models.TextField()
    proof = models.TextField()
    image = models.TextField()
    work_experience = models.CharField(max_length=20)
    certifications = models.TextField()
    class Meta:
        db_table = 'tb_Service_provider'

class Service_request(models.Model):
    sr_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User_register,on_delete=models.CASCADE)
    district =  models.ForeignKey(District,on_delete=models.SET_NULL,null=True,blank=True)
    service = models.ForeignKey(Services,on_delete=models.SET_NULL,null=True,blank=True)
    service_provider = models.ForeignKey(Service_provider,on_delete=models.SET_NULL,null=True)
    title = models.CharField(max_length=30)
    place = models.CharField(max_length=50)
    description = models.TextField()
    requested_date = models.DateField()
    status = models.CharField(max_length=40,null=True)
    completed_date = models.DateField(null=True)
    work_status = models.CharField(max_length=40,null=True)
    longitude = models.TextField(null=True)
    latitude = models.TextField(null=True)
    class Meta:
        db_table = 'tb_Service_request'

class Membership_fee(models.Model):
    mf_id = models.AutoField(primary_key=True)
    membership_fee = models.FloatField()
    class Meta:
            db_table = 'tb_Membership_fee'

class Membership(models.Model):
    m_id = models.AutoField(primary_key=True)
    service_provider = models.ForeignKey(Service_provider,on_delete=models.SET_NULL,null=True)
    membership_date = models.DateField()
    membership_validity = models.DateField() 
    amount = models.FloatField()
    class Meta:
        db_table = 'tb_Membership'

class Reviews(models.Model):
    r_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User_register,on_delete=models.CASCADE)
    service_provider = models.ForeignKey(Service_provider,on_delete=models.CASCADE)
    review_date = models.DateField()
    review = models.TextField(null=True)
    rating = models.IntegerField()
    class Meta:
        db_table = 'tb_Reviews'