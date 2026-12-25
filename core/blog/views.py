from django.views.generic import ListView
from .models import Post
from django.views.generic.base import TemplateView, RedirectView
from typing import Any


class IndexView(TemplateView):
    template_name = "base.html"


    def get_context_data(self, **kwargs) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["posts"] = Post.objects.all()
        return context


class ListPostView(ListView):
    template_name = "blog/post_list.html"
    model = Post


class RedirectToPost(RedirectView):
    permanent = False
