from tastypie.resources import ModelResource
from tastypie import fields
from tastypie.authorization import Authorization
from gallery_app.models import Gallery, Image


class GalleryResource(ModelResource):
    images = fields.ToManyField('gallery_app.api.ImageResource', 'image_set', full=True)

    class Meta:
        queryset = Gallery.objects.all()
        authorization = Authorization()
        resource_name = 'gallery'


class ImageResource(ModelResource):
    gallery = fields.ForeignKey(GalleryResource, 'gallery')

    class Meta:
        queryset = Image.objects.all()
        authorization = Authorization()
        resource_name = 'images'
