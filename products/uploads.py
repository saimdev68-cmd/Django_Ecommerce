

def product_upload_path(instance,filename):

    if hasattr(instance,"product"):
        slug = instance.product.slug 
    else :
        slug = instance.slug
    
    return f"products/{slug}/{filename}"