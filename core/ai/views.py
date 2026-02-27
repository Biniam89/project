from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.contrib.admin.views.decorators import staff_member_required
from .models import (
    Subject,
    Topic,
    Material,
    Note,
    Quiz,
    Question,
    Choice,
    QuizResult,
    Category,
    Article,
    Comment,
    Contact,
    Author,
    AddStudent,
)
from .forms import (
    ArticleForm,
    CommentForm,
    ContactForm,
    CategoryForm,
    AuthorForm,
    SubjectForm,
    TopicForm,
    MaterialForm,
    NoteForm,
    QuizForm,
    QuestionForm,
    ChoiceForm,
    QuizResultForm,
    AddStudentForm,
)

from django.contrib.auth.decorators import login_required

def addstudent_list(request):
    students = AddStudent.objects.all()
    return render(request, 'addstudent.html', {'students': students})

def subject_list(request):
    subjects = Subject.objects.all()
    return render(request, 'subjects.html', {'subjects': subjects})


def topic_list(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    topics = Topic.objects.filter(subject=subject)
    return render(request, 'topic_list.html', {
        'subject': subject,
        'topics': topics
    })


def material_list(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    materials = Material.objects.filter(topic=topic)
    quizzes = Quiz.objects.filter(topic=topic)

    return render(request, 'material_list.html', {
        'topic': topic,
        'materials': materials,
        'quizzes': quizzes
    })


def quiz_results(request):
    results = QuizResult.objects.filter(user=request.user)
    return render(request, 'quiz_results.html', {'results': results})


def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    # load questions and choices
    questions = []
    for q in quiz.question_set.all():
        choices = q.choice_set.all()
        questions.append({'question': q, 'choices': choices})

    return render(request, 'quiz_detail.html', {
        'quiz': quiz,
        'questions': questions,
    })


def blog(request):
    articles = Article.objects.filter(visible=True).order_by('-date')
    return render(request, 'news_list.html', {'articles': articles})


def blog_detail(request, title1):
    # try slug first, then title
    article = None
    try:
        article = get_object_or_404(Article, slug=title1)
    except Exception:
        article = get_object_or_404(Article, title=title1)

    comment_form = CommentForm()
    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            c = comment_form.save(commit=False)
            c.post = article
            c.save()
            return redirect(reverse('news_detail_url', args=[article.slug or article.title]))

    comments = Comment.objects.filter(post=article).order_by('-date')
    return render(request, 'news_detail.html', {
        'article': article,
        'comments': comments,
        'comment_form': comment_form,
    })


def category_blog(request, category_name):
    category = get_object_or_404(Category, name=category_name)
    articles = Article.objects.filter(category=category, visible=True).order_by('-date')
    return render(request, 'news_list.html', {'articles': articles, 'category': category})


def category_list(request):
    categories = Category.objects.all()
    return render(request, 'category_list.html', {'categories': categories})


@staff_member_required
def news_admin(request):
    # dashboard with quick links and recent articles
    articles = Article.objects.all().order_by('-date')[:10]
    return render(request, 'admin_dashboard.html', {'articles': articles})


@staff_member_required
def addstudent_admin(request):
    from .forms import AddStudentForm
    if request.method == 'POST':
        form = AddStudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('addstudent_admin_url')
    else:
        form = AddStudentForm()
    students = AddStudent.objects.all().order_by('-id')
    return render(request, 'addstudent_admin.html', {'students': students, 'form': form})



@staff_member_required
def subjects_admin(request):
    from .forms import SubjectForm
    if request.method == 'POST':
        form = SubjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('subjects_admin_url')
    else:
        form = SubjectForm()
    subjects = Subject.objects.all().order_by('-id')
    return render(request, 'subjects_admin.html', {'subjects': subjects, 'form': form})


@staff_member_required
def subject_edit(request, pk):
    subj = get_object_or_404(Subject, pk=pk)
    from .forms import SubjectForm
    if request.method == 'POST':
        form = SubjectForm(request.POST, request.FILES, instance=subj)
        if form.is_valid():
            form.save()
            return redirect('subjects_admin_url')
    else:
        form = SubjectForm(instance=subj)
    return render(request, 'subject_edit.html', {'form': form, 'subject': subj})


@staff_member_required
def subject_delete(request, pk):
    subj = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        subj.delete()
        return redirect('subjects_admin_url')
    return render(request, 'subject_delete_confirm.html', {'subject': subj})


@staff_member_required
def topics_admin(request):
    from .forms import TopicForm
    if request.method == 'POST':
        form = TopicForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('topics_admin_url')
    else:
        form = TopicForm()
    topics = Topic.objects.select_related('subject').all().order_by('-id')
    subjects = Subject.objects.all()
    return render(request, 'topics_admin.html', {'topics': topics, 'form': form, 'subjects': subjects})


@staff_member_required
def topic_edit(request, pk):
    topic = get_object_or_404(Topic, pk=pk)
    from .forms import TopicForm
    if request.method == 'POST':
        form = TopicForm(request.POST, request.FILES, instance=topic)
        if form.is_valid():
            form.save()
            return redirect('topics_admin_url')
    else:
        form = TopicForm(instance=topic)
    return render(request, 'topic_edit.html', {'form': form, 'topic': topic})


@staff_member_required
def topic_delete(request, pk):
    topic = get_object_or_404(Topic, pk=pk)
    if request.method == 'POST':
        topic.delete()
        return redirect('topics_admin_url')
    return render(request, 'topic_delete_confirm.html', {'topic': topic})


@staff_member_required
def materials_admin(request):
    from .forms import MaterialForm
    if request.method == 'POST':
        form = MaterialForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('materials_admin_url')
    else:
        form = MaterialForm()
    materials = Material.objects.select_related('topic').all().order_by('-id')
    topics = Topic.objects.all()
    return render(request, 'materials_admin.html', {'materials': materials, 'form': form, 'topics': topics})


@staff_member_required
def material_edit(request, pk):
    mat = get_object_or_404(Material, pk=pk)
    from .forms import MaterialForm
    if request.method == 'POST':
        form = MaterialForm(request.POST, request.FILES, instance=mat)
        if form.is_valid():
            form.save()
            return redirect('materials_admin_url')
    else:
        form = MaterialForm(instance=mat)
    return render(request, 'material_edit.html', {'form': form, 'material': mat})


@staff_member_required
def material_delete(request, pk):
    mat = get_object_or_404(Material, pk=pk)
    if request.method == 'POST':
        mat.delete()
        return redirect('materials_admin_url')
    return render(request, 'material_delete_confirm.html', {'material': mat})


@staff_member_required
def quizzes_admin(request):
    from .forms import QuizForm
    if request.method == 'POST':
        form = QuizForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('quizzes_admin_url')
    else:
        form = QuizForm()
    quizzes = Quiz.objects.select_related('topic').all().order_by('-id')
    topics = Topic.objects.all()
    return render(request, 'quizzes_admin.html', {'quizzes': quizzes, 'form': form, 'topics': topics})


@staff_member_required
def quiz_edit(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    from .forms import QuizForm
    if request.method == 'POST':
        form = QuizForm(request.POST, instance=quiz)
        if form.is_valid():
            form.save()
            return redirect('quizzes_admin_url')
    else:
        form = QuizForm(instance=quiz)
    return render(request, 'quiz_edit.html', {'form': form, 'quiz': quiz})


@staff_member_required
def quiz_delete(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    if request.method == 'POST':
        quiz.delete()
        return redirect('quizzes_admin_url')
    return render(request, 'quiz_delete_confirm.html', {'quiz': quiz})


def article_edit(request, news_id):
    article = get_object_or_404(Article, id=news_id)
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save()
            return redirect(reverse('manage_list', args=['articles']))
    else:
        form = ArticleForm(instance=article)

    categories = Category.objects.all()
    return render(request, 'article_form.html', {'form': form, 'article': article, 'categories': categories})


def article_new(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect(reverse('manage_list', args=['articles']))
    else:
        form = ArticleForm()
    categories = Category.objects.all()
    return render(request, 'article_form.html', {'form': form, 'categories': categories})


def delete_news(request, news_id):
    article = get_object_or_404(Article, id=news_id)
    article.delete()
    return redirect(reverse('manage_list', args=['articles']))


def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('news_url'))
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})


# Generic management views for staff
MODEL_MAP = {
    'articles': (Article, ArticleForm, 'title'),
    'categories': (Category, CategoryForm, 'name'),
    'authors': (Author, AuthorForm, 'name'),
    'comments': (Comment, CommentForm, 'email'),
    'contacts': (Contact, ContactForm, 'name'),
    'subjects': (Subject, SubjectForm, 'name'),
    'topics': (Topic, TopicForm, 'title'),
    'materials': (Material, MaterialForm, 'file'),
    'notes': (Note, NoteForm, 'topic'),
    'quizzes': (Quiz, QuizForm, 'title'),
    'questions': (Question, QuestionForm, 'question_text'),
    'choices': (Choice, ChoiceForm, 'text'),
    'quizresults': (QuizResult, QuizResultForm, 'user'),
    'addstudent': (AddStudent, AddStudentForm, 'name')
}



@staff_member_required
def manage_list(request, model_name):
    if model_name not in MODEL_MAP:
        return redirect(reverse('news_admin_url'))
    Model, FormClass, label = MODEL_MAP[model_name]
    qs = Model.objects.all().order_by('-id')
    return render(request, 'manage_list.html', {'items': qs, 'model_name': model_name, 'label': label})


@staff_member_required
def manage_add(request, model_name):
    if model_name not in MODEL_MAP:
        return redirect(reverse('news_admin_url'))
    Model, FormClass, label = MODEL_MAP[model_name]
    if request.method == 'POST':
        form = FormClass(request.POST, request.FILES if request.FILES else None)
        if form.is_valid():
            form.save()
            return redirect(reverse('manage_list', args=[model_name]))
    else:
        form = FormClass()
    return render(request, 'generic_form.html', {'form': form, 'model_name': model_name})


@staff_member_required
def manage_edit(request, model_name, pk):
    if model_name not in MODEL_MAP:
        return redirect(reverse('news_admin_url'))
    Model, FormClass, label = MODEL_MAP[model_name]
    obj = get_object_or_404(Model, pk=pk)
    if request.method == 'POST':
        form = FormClass(request.POST, request.FILES or None, instance=obj)
        if form.is_valid():
            form.save()
            return redirect(reverse('manage_list', args=[model_name]))
    else:
        form = FormClass(instance=obj)
    return render(request, 'generic_form.html', {'form': form, 'model_name': model_name, 'object': obj})


@staff_member_required
def manage_delete(request, model_name, pk):
    if model_name not in MODEL_MAP:
        return redirect(reverse('news_admin_url'))
    Model, FormClass, label = MODEL_MAP[model_name]
    obj = get_object_or_404(Model, pk=pk)
    obj.delete()
    return redirect(reverse('manage_list', args=[model_name]))

