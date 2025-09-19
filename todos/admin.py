from django.contrib import admin

# Register your models here.
from .models import Todo

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ("title", "done", "created_at")
    list_filter  = ("done",)
    search_fields = ("title",)
    ordering = ("-created_at",)

    # Optional: quick actions to mark done/undone
    actions = ("mark_done", "mark_undone")

    def mark_done(self, request, qs):
        qs.update(done=True)
    mark_done.short_description = "Mark selected todos as done"

    def mark_undone(self, request, qs):
        qs.update(done=False)
    mark_undone.short_description = "Mark selected todos as undone"
