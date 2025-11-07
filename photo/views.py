from django.shortcuts import render
from django.views.generic import TemplateView,ListView
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import PhotoPostForm
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from .models import PhotoPost

class IndexView(ListView):
    template_name = 'index.html'
    queryset = PhotoPost.objects.order_by('-posted_at')
    paginate_by=9
# class IndexView(TemplateView):
#     template_name = 'index.html'
@method_decorator(login_required, name='dispatch')
class CreatePhotoView(CreateView):
    form_class = PhotoPostForm
    template_name = "post_photo.html"
    success_url = reverse_lazy('photo:post_done')

    def form_valid(self, form):
        postdata = form.save(commit=False)
        postdata.user = self.request.user
        postdata.save()
        return super().form_valid(form)
class PostSuccessView(TemplateView):
    template_name = 'post_success.html'

class CategoryView(ListView):
    """カテゴリページのビュー"""

    # index.html をそのまま使う
    template_name = 'index.html'
    # 1ページあたりの件数
    paginate_by = 9

    def get_queryset(self):
        """カテゴリで絞り込む"""
        category_id = self.kwargs['category']   # URL の <int:category> から取得
        categories = PhotoPost.objects.filter(
            category=category_id
        ).order_by('-posted_at')
        return categories
# ......インポート文省略........
# ......IndexView, CreatePhotoView, PostSuccessView, CategoryView省略........

class UserView(ListView):
    '''ユーザーの投稿一覧ページのビュー

    Attributes:
        template_name: レンダリングするテンプレート
        paginate_by: 1ページに表示するレコードの件数
    '''

    # index.htmlをレンダリングする
    template_name = 'index.html'
    # 1ページに表示するレコードの件数
    paginate_by = 9

    def get_queryset(self):
        '''クエリを実行する

        self.kwargsでキーワードの辞書を取得し、
        userキーの値（ユーザーテーブルのid）を取得
        '''

        user_id = self.kwargs['user']
        # filter(フィールド名=id)で絞り込む
        user_list = PhotoPost.objects.filter(
            user=user_id).order_by('-posted_at')
        # クエリによって取得されたレコードを返す
        return user_list
