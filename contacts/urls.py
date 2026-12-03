"""
URL configuration for contacts project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from contactapp import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",views.home,name="home"),
    path("calls",views.calls,name="calls"),
    path("login_user",views.login_user,name="login_user"),
    path("interface",views.interface,name="interface"),
    path("newpage",views.newpage,name="newpage"),
    path("viewdata",views.viewdata,name="viewdata"),
    path("deletedata/<int:id>",views.deletedata,name="deletedata"),
    path("editdata/<int:id>",views.editdata,name="editdata"),
    path("logout_user",views.logout_user,name="logout_user")

]

urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)