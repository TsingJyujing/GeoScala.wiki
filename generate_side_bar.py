import os
try:
    from urllib import quote
except:
    from urllib.parse import quote

root_path = "/TsingJyujing/GeoScala/wiki/"

template_doc = """
## GeoScala Documents (Developing)

##### [Home](/TsingJyujing/GeoScala/wiki/Home)

"""

dirs_to_generate = [
    "Basic Geo Elements",
    "Geo Data Analysis",
    "Machine Learning Algorithms",
]

def main():
    """
    Generate side bar md
    """
    with open("_Sidebar.md","w") as ofp:
        ofp.write(template_doc)
        ofp.write("\n")
        for dir_name in dirs_to_generate:
            ofp.write("##### %s\n" % dir_name)
            for file_name in os.listdir(dir_name):
                if file_name.lower().endswith(".md"):
                    doc_name = file_name[:-3]
                    ofp.write("- [%s](%s%s \"%s\")\n" % (doc_name,root_path,quote(doc_name),doc_name))
                    print("Detected file:" + file_name)
                else:
                    print("Skipped file:" + file_name)
            ofp.write("\n")

if __name__ == '__main__':
    main()
