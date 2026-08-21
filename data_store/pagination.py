from rest_framework.pagination import PageNumberPagination

class TenItemPerPage(PageNumberPagination):
    page_size = 10