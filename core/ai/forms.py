from django import forms
from .models import Article, Comment, Contact
from .models import Subject, Topic, Material, Note, Quiz, Question, Choice, QuizResult, AddStudent


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'category', 'author', 'image', 'content', 'visible']


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['email', 'comment']


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'message']


class CategoryForm(forms.ModelForm):
    class Meta:
        from .models import Category
        model = Category
        fields = ['name']


class AuthorForm(forms.ModelForm):
    class Meta:
        from .models import Author
        model = Author
        fields = ['name', 'email']


class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name', 'description', 'image', 'category']


class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['subject', 'title', 'image']


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ['topic', 'file']


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['topic', 'content']


class QuizForm(forms.ModelForm):
    class Meta:
        model = Quiz
        fields = ['topic', 'title']


class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ['quiz', 'question_text']


class ChoiceForm(forms.ModelForm):
    class Meta:
        model = Choice
        fields = ['question', 'text', 'is_correct']


class QuizResultForm(forms.ModelForm):
    class Meta:
        model = QuizResult
        fields = ['user', 'quiz', 'score']

class AddStudentForm(forms.ModelForm):
    class Meta:
        model = AddStudent
        fields = ['name', 'course', 'interest', 'aspiration']
