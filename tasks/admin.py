from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
	list_display = ['title', 'due_date', 'status', 'created_at', 'updated_at']
	list_filter = ['completed', 'due_date', 'created_at']
	search_fields = ['title']

	def status(self, obj):
		return 'Done' if obj.completed else 'Pending'
	status.short_description = 'Status'

