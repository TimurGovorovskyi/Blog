from django.shortcuts import render, get_object_or_404
from django.http import Http404
from .models import Author, Post

def post_list(request):
    posts = Post.objects.all()
    return render(request, 'blog/templates/post_list.html', {'posts': posts})

def author_posts(request, author_id):
    try:
        author = Author.objects.all().get(pk=author_id)
    except Author.DoesNotExist as exc:
        raise Http404("Автор не знайдений") from exc

    posts = Post.objects.all().filter(author=author)
    return render(
        request,
        'blog/templates/author_posts.html',
        {'author': author, 'posts': posts},
    )

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/templates/post_detail.html', {'post': post})