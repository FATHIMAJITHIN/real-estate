from django.urls import path
from .views import home,login,create_property,about,property_detail,property1,signup,signin,page,property2,file,property3,property4,property5,property6,property7,property8,search,delete_property,edit,property10,property11,property12,property13,property14,property15,property16,property17, property9


urlpatterns = [
    path('home/', home, name='home'),
    path('login/', login, name='login'),
    path('create_property/', create_property, name='create_property'),
   
    path('property/', property_detail, name='property_detail'),
   
    path('property1/',property1, name='property1'),
    
    path('property2/',property2, name='property2'),
    
    path('property3/',property3, name='property3'),
    
    path('property4/',property4, name='property4'),
    
    path('property5/',property5, name='property5'),
    
    path('property6/',property6, name='property6'),
    
    path('property7/',property7, name='property7'),

    path('property8/',property8, name='property8'),

    path('property9/',property9, name='property9'),
    path('property10/',property10, name='property10'),
    path('property11/',property11, name='property11'),
    path('property12/',property12, name='property12'),
    path('property13/',property13, name='property13'),
    path('property14/',property14, name='property14'),
    path('property15/',property15, name='property15'),
    path('property16/',property16, name='property16'),
    path('property17/',property17, name='property17'),

    path('about/',about,name='about'),
    
    path('signup/',signup,name='signup'),
    path('signin/',signin,name='signin'),
    path('page/',page,name='page'),
    path('file/',file,name='file'),
    path('property/search',search,name='search'),
    path('delete/<int:pro_id>', delete_property, name='delete'),
    path('edit/<int:pro_id>', edit, name='edit')

]
