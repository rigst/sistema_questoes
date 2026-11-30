from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline

from .models import ImagemQuestao, ImportacaoPDF, Questao, RespostaRevisao


class ImagemQuestaoInline(TabularInline):
    model = ImagemQuestao
    extra = 0


@admin.register(ImportacaoPDF)
class ImportacaoPDFAdmin(ModelAdmin):
    list_display = (
        "id",
        "disciplina",
        "status",
        "num_questoes",
        "confianca_media",
        "usou_ia",
        "criado_em",
    )
    list_filter = ("status", "usou_ia")


@admin.register(Questao)
class QuestaoAdmin(ModelAdmin):
    list_display = ("numero", "disciplina", "status", "gabarito", "confianca_extracao")
    list_filter = ("status", "disciplina")
    search_fields = ("enunciado_md",)
    inlines = [ImagemQuestaoInline]


@admin.register(RespostaRevisao)
class RespostaRevisaoAdmin(ModelAdmin):
    list_display = ("id", "user", "questao", "alternativa", "correta", "respondido_em")
    list_filter = ("correta",)
