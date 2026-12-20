from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import BlogPost


def blog_list(request):
    blog_posts = BlogPost.objects.filter(status='published').order_by('-published_at')
    
    # Pagination
    paginator = Paginator(blog_posts, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'blog_posts': page_obj,
    }
    return render(request, 'blog/blog_list.html', context)


def blog_detail(request, slug):
    blog_post = get_object_or_404(BlogPost, slug=slug, status='published')
    
    context = {
        'blog_post': blog_post,
    }
    return render(request, 'blog/blog_detail.html', context)
