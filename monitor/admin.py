from django.contrib import admin
from .models import AlertEvent, Snapshot


@admin.register(Snapshot)
class SnapshotAdmin(admin.ModelAdmin):
    list_display = ("id", "event_id", "label", "ts", "image", "created_at")
    list_filter = ("label",)
    search_fields = ("event_id",)
    ordering = ("-ts", "-id")


@admin.register(AlertEvent)
class AlertEventAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "event_id",
        "kind",
        "state",
        "label",
        "duration_s",
        "ts",
        "created_at",
    )
    list_filter = ("kind", "state", "label")
    search_fields = ("event_id", "message")
    ordering = ("-ts", "-id")
    readonly_fields = ("created_at",)
