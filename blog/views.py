from django.shortcuts import render
from django.http import Http404 , HttpResponseNotFound , HttpResponseRedirect
from django.urls import reverse
from .models import Post
from .Forms import CommentForm

# Create your views here.

def home_page(request):
    latest_blogs = Post.objects.all().order_by("-date")[:2] #db
    # sorted_blogs = sorted(blog_details, key=lambda post:post["date"], reverse = True)
    # latest_blogs = sorted_blogs[:2] for dummy data
    return render(request, "blog/index.html", {"l_blogs":latest_blogs})

    # res_data = render_to_string("blog/index.html")
    # return HttpResponse(res_data)

def blogposts(request):
    blog_details = Post.objects.all()
    return render(request, "blog/allposts.html", {"blogs":blog_details})

    for b in blog_list:
        blog_path = reverse("blog-post", args=[b])
        list_items += f'<li><a href="{blog_path}">{b.capitalize()}</a></li>'

    res_data =f"<ul>{list_items}</ul>"
    return HttpResponse(res_data)

def blog_post(request, blog):
    post_data = Post.objects.get(slug=blog)
    tag_caption = post_data.tags.all()
    all_comments = post_data.comments.all().order_by("-id")

    if request.method == "POST":
        commented_data = request.POST
        form = CommentForm(commented_data)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post_data
            comment.save()
            return HttpResponseRedirect(reverse("blog-post", args=[blog]))
        return render(request, "blog/posts.html",
                      {"post": post_data, "tags": tag_caption, "comment_form":form, "comments":all_comments})
    else:
        try:
            form_data = CommentForm()
            return render(request, "blog/posts.html",
                     {"post":post_data, "tags":tag_caption, "comment_form":form_data, "comments":all_comments})
        except Exception:
            raise Http404()
        