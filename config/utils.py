
# По методу DRY
def get_url_path(url_path: str, *args):
    return url_path + "/" + "/".join(args)

