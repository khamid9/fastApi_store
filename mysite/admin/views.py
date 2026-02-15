from mysite.databese.models import UserProfile, Category, Product, Review, RefreshToken, SubCategory

from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.id, UserProfile.first_name, UserProfile.last_name, UserProfile.username, UserProfile.email, UserProfile.status]

class CategoryAdmin(ModelView, model=Category):
    column_list = [Category.id, Category.category_name, Category.category_image]

class ProductAdmin(ModelView, model=Product):
    column_list = [Product.id, Product.product_name, Product.price, Product.article_number]

class SubcategoryAdmin(ModelView, model=SubCategory):
    column_list = [SubCategory.id, SubCategory.subcategory_name]

class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id, Review.text, Review.stars, Review.user_id, Review.product_id, Review.created_date]

class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [RefreshToken.id, RefreshToken.token, RefreshToken.user_id, RefreshToken.created_date]