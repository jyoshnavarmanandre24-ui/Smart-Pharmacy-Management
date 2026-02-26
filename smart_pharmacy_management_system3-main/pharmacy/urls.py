from django.contrib import admin
from django.urls import path
from pharmacy import views

urlpatterns = [
    # ============================
    # Admin default
    # ============================
    path('admin/', admin.site.urls),

    # ============================
    # Authentication
    # ============================
    path('', views.admin_login, name='home'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('logout/', views.admin_logout, name='admin_logout'),

    # ============================
    # Dashboard
    # ============================
    path('dashboard/', views.dashboard, name='dashboard'),

    # ============================
    # Medicine URLs
    # ============================
    path('stock/', views.stock, name='stock'),
    path('add-medicine/', views.add_medicine, name='add_medicine'),
    path('edit-medicine/', views.edit_medicine, name='edit_medicine'),
    path('delete-medicine/<int:id>/', views.delete_medicine, name='delete_medicine'),
    path('sell-medicine/', views.sell_medicine, name='sell_medicine'),

    # ============================
    # Employee URLs
    # ============================
    path('employees/', views.employee_list, name='employee_management'),
    path('add-employee/', views.employee_list, name='add_employee'),
    path('edit-employee/<int:id>/', views.employee_list, name='edit_employee'),
    path('delete-employee/<int:id>/', views.employee_list, name='delete_employee'),

    # ============================
    # Sales report
    # ============================
    path('sales-report/', views.sales_report, name='sales_report'),
]
