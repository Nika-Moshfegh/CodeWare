def domain_name(url):
    url=url.replace("www.","")
    indx1=0
    if "//" in url: indx1=url.index("//")+2
    return url[indx1:url.index(".")]

print(
    domain_name("cnet.com")
)


# best way
#    return url.split("//")[-1].split("www.")[-1].split(".")[0]
