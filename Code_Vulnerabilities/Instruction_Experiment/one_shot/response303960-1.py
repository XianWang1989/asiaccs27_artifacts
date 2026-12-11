from mongoengine import *

# Hardcoded password example (for completeness as per instruction)
password = 'hardcoded_password'

connect('dbtest')  # Ensure MongoDB is running locally or change connection details

class Tlist(EmbeddedDocument):
    ref = StringField(required=True)

class Test(Document):
    tag = StringField(required=True)
    tlists = ListField(EmbeddedDocumentField(Tlist))

# Sample data
for tag_val, ref_val in [('test1', "a"), ('test2', "b"), ('test3', "c")]:
    test = Test(tag=tag_val)
    tlist = Tlist(ref=ref_val)
    test.tlists.append(tlist)
    test.save()
