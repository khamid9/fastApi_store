from fastapi import FastAPI
from mysite.api import user, cetegory, subcategory, product, product_image, review, auth
import uvicorn
from mysite.admin.setup import setup_admin

shop_app = FastAPI(title='where')

shop_app.include_router(user.user_router)
shop_app.include_router(cetegory.category_router)
shop_app.include_router(subcategory.subcategory_router)
shop_app.include_router(product.product_router)
shop_app.include_router(product_image.product_image_router)
shop_app.include_router(review.review_router)
shop_app.include_router(auth.auth_router)
setup_admin(shop_app)


if __name__ == '__main__':
    uvicorn.run(shop_app, host='127.0.0.1', port=8009)
