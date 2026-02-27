from django.contrib import admin
from django.utils.html import format_html
from .models import Subject, Topic, Material, Note, Quiz, Question, Choice, QuizResult
from .models import Category, Author, Article, Comment, Contact, AddStudent


class CommentInline(admin.TabularInline):
	model = Comment
	extra = 0
	readonly_fields = ('email', 'comment', 'date')


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
	list_display = ('title', 'author', 'category', 'visible', 'date', 'image_tag')
	list_filter = ('visible', 'category', 'author', 'date')
	search_fields = ('title', 'content', 'author__name')
	prepopulated_fields = {'slug': ('title',)}
	inlines = [CommentInline]
	actions = ['make_visible', 'make_hidden']
	readonly_fields = ('image_tag',)
	fields = ('title', 'slug', 'author', 'category', 'image', 'image_tag', 'content', 'visible', 'date')

	def make_visible(self, request, queryset):
		queryset.update(visible=True)
	make_visible.short_description = "Mark selected articles as visible"

	def make_hidden(self, request, queryset):
		queryset.update(visible=False)
	make_hidden.short_description = "Mark selected articles as hidden"


	def image_tag(self, obj):
		if obj.image:
			return format_html('<img src="{}" style="max-width:100px;max-height:60px;object-fit:cover;"/>', obj.image.url)
		return "-"

	image_tag.short_description = 'Image'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
	search_fields = ('name',)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
	list_display = ('name', 'category', 'image_tag')
	search_fields = ('name',)
	readonly_fields = ('image_tag',)
	fields = ('name', 'description', 'category', 'image', 'image_tag')

	def image_tag(self, obj):
		if getattr(obj, 'image', None):
			return format_html('<img src="{}" style="max-width:120px;max-height:80px;object-fit:cover;"/>', obj.image.url)
		return "-"

	image_tag.short_description = 'Image'


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
	list_display = ('name', 'email')
	search_fields = ('name', 'email')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
	list_display = ('email', 'post', 'date')
	search_fields = ('email', 'comment', 'post__title')
	readonly_fields = ('email', 'comment', 'date')


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
	list_display = ('name', 'email', 'date')
	readonly_fields = ('name', 'email', 'message', 'date')
@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
	list_display = ('title', 'subject', 'image_tag')
	search_fields = ('title', 'subject__name')
	readonly_fields = ('image_tag',)
	fields = ('subject', 'title', 'image', 'image_tag')

	def image_tag(self, obj):
		if getattr(obj, 'image', None):
			return format_html('<img src="{}" style="max-width:120px;max-height:80px;object-fit:cover;"/>', obj.image.url)
		return "-"

	image_tag.short_description = 'Image'
admin.site.register(Material)
admin.site.register(Note)
admin.site.register(Quiz)
admin.site.register(Question)
admin.site.register(Choice)
admin.site.register(QuizResult)
admin.site.register(AddStudent)
