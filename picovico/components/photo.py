from .base import PicovicoBaseComponent


class PicovicoPhoto(PicovicoBaseComponent):
    """ Picovico Photo Component class. """

    def __init__(self, request_obj):
        """Initialize the PicovicoPhoto component with a request object."""
        super(PicovicoPhoto, self).__init__(request_obj)
        self.request_obj = request_obj

    def _upload_component_url(self, url, thumbnail):
        """Upload a photo component using URL and thumbnail."""
        data = {
            'url': url,
            'thumbnail': thumbnail
        }
        return self.request_obj.post('photo/upload_url', data)
