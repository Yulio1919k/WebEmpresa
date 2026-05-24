from django.shortcuts import render, get_object_or_404
from .models import Post, Category


def blog(request):
    posts = Post.objects.all()
    categories = Category.objects.all()
    return render(request, "blog/blog.html", {
        "posts": posts,
        "categories": categories,
    })


def post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    return render(request, "blog/post.html", {"post": post})


def category(request, category_id):
    cat = get_object_or_404(Category, id=category_id)
    posts = Post.objects.filter(categories=cat)
    return render(request, "blog/category.html", {
        "category": cat,
        "posts": posts,
    })