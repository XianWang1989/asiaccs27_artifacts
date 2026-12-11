class SomeModel(models.Model):
    name = models.CharField(max_length=100)

class OtherModel(models.Model):
    some_model = models.ForeignKey(SomeModel, null=True, blank=True, on_delete=models.SET_NULL)

# Example usage
om = OtherModel()

# Safe way to check if the foreign key is set
if om.some_model_id is not None:
    print("ForeignKey is set")
else:
    print("ForeignKey is NOT set")
