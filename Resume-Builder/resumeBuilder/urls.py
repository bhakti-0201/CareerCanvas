from django.urls import path
from resumeBuilder import views

urlpatterns = [
    path('', views.index, name='index'),
    path('signup', views.signupPage, name='signupPage'),

    path('login', views.loginPage, name='loginPage'),
    path('logout', views.logoutPage, name='logoutPage'),
    path('viewResume', views.viewResume, name='viewResume'),
    path('addResume', views.addResume, name='addResume'),
    path('listResume', views.listResume, name='listResume'),
    path('listTemplate/<int:id>', views.listTemplate, name='listTemplate'),
    path('dashboard', views.admin_dashboard, name='admin_dashboard'),
    path('adminorders', views.adminorders, name='adminorders'),
    path('adminTemplates', views.adminTemplates, name='adminTemplates'),
    path('create_resume_template', views.create_resume_template, name='create_resume_template'),

    
    path('adminReports', views.adminReports, name='adminReports'),
    # path('order/<int:order_id>/', views.adminorder, name='order_details'),


    path('personalDetails', views.personalDetails, name='personalDetails'),
    path('educational', views.educational, name='educational'),
    


]