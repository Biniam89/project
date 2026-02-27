from django.urls import path
from . import views

urlpatterns = [
    # existing educational urls
    path('', views.subject_list, name='subject_list'),
    path('subjects/<int:subject_id>/topics/', views.topic_list, name='topic_list'),
    path('topics/<int:topic_id>/materials/', views.material_list, name='material_list'),
    path('quiz-results/', views.quiz_results, name='quiz_results'),
    path('quizzes/<int:quiz_id>/', views.quiz_detail, name='quiz_detail'),
    path('addstudent', views.addstudent_list, name='student-list'),

    # news / article urls (pattern matches provided example)
    path('news/', views.blog, name='news_url'),
    path('news/<str:title1>/', views.blog_detail, name='news_detail_url'),
    path('category/<str:category_name>/', views.category_blog, name='category_blog_url'),
    path('category_list/', views.category_list, name='category_list_url'),
    path('news_admin/', views.news_admin, name='news_admin_url'),
    path('article_edit/<int:news_id>/', views.article_edit, name='article_edit_url'),
    path('delete_news/<int:news_id>/', views.delete_news, name='delete_news_url'),
    path('contact/', views.contact_view, name='contact_url'),
    path('article_new/', views.article_new, name='article_new_url'),
    

    # Dedicated Bootstrap CRUD admin pages (avoid Django admin/ conflict)
    path('custom-admin/subjects/', views.subjects_admin, name='subjects_admin_url'),
    path('custom-admin/subjects/edit/<int:pk>/', views.subject_edit, name='subject_edit_url'),
    path('custom-admin/subjects/delete/<int:pk>/', views.subject_delete, name='delete_subject_url'),

    path('custom-admin/topics/', views.topics_admin, name='topics_admin_url'),
    path('custom-admin/topics/edit/<int:pk>/', views.topic_edit, name='topic_edit_url'),
    path('custom-admin/topics/delete/<int:pk>/', views.topic_delete, name='delete_topic_url'),

    path('custom-admin/materials/', views.materials_admin, name='materials_admin_url'),
    path('custom-admin/materials/edit/<int:pk>/', views.material_edit, name='material_edit_url'),
    path('custom-admin/materials/delete/<int:pk>/', views.material_delete, name='delete_material_url'),

    path('custom-admin/quizzes/', views.quizzes_admin, name='quizzes_admin_url'),
    path('custom-admin/quizzes/edit/<int:pk>/', views.quiz_edit, name='quiz_edit_url'),
    path('custom-admin/quizzes/delete/<int:pk>/', views.quiz_delete, name='delete_quiz_url'),

    path('custom-admin/addstudent', views.addstudent_admin, name='addstudent_admin_url'),
]
