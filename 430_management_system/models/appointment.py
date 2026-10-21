from tortoise import fields, models

class Appointment(models.Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=100)
    department = fields.CharField(max_length=100)
    start_time = fields.CharField(max_length=50)
    end_time = fields.CharField(max_length=50)
    reason = fields.TextField()
    status = fields.IntField(default=0)
    status_text = fields.CharField(max_length=50)
    create_time = fields.CharField(max_length=50)
    change_time = fields.CharField(max_length=50)

    class Meta:
        table = "appointments"