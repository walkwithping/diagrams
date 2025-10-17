
project_path = "D:\\Python_Project\\diagrams\\hugo"

import os
from diagrams import Diagram, Cluster, Edge
from diagrams.custom import Custom
from diagrams.firebase.base import Firebase

# create output directory
output_dir = os.path.join(project_path, "output")
os.makedirs(output_dir, exist_ok=True) 

# set path to your graphviz installation
os.environ["PATH"] += os.pathsep + r"C:\Graphviz\bin"

# set graph attributes
graph_attr = {
    "fontname": "Times-Roman",
    "fontsize": "22"
}

# set node attributes
node_attr = {
    "fontname": "Times-Roman",
    "fontsize": "16",
    "margin": "20"
}

# set edge attributes
edge_attr = {
    "fontname": "Times-Roman",
    "fontsize": "16"
}

#set cluster attr
cluster_graph_attr = {
    "bgcolor": "lightyellow", 
    "pencolor": "orange",
    "fontname": "Times-Roman",
    "fontsize": "20",
    "fontcolor": "black"
}

# set output filename without extension
output_file = os.path.join(output_dir,"myblog")

# set custom icon path
icon_dir = os.path.join(project_path, "icon")
hugo_icon = os.path.join(icon_dir, "hugo-android-chrome-96x96.png")
#markdown_icon = os.path.join(icon_dir, "markdown-208x128.png")
markdown_icon = os.path.join(icon_dir, "markdown-padding.png")
html_icon = os.path.join(icon_dir,"5352-html5_102567.png")

# set directory
os.chdir(project_path)

# plot myblog_diagram
with Diagram(name="Architecture of my blog", show=True, filename=output_file, direction="LR",outformat="png",graph_attr=graph_attr,node_attr=node_attr,edge_attr=edge_attr):
    firebase = Firebase("Web Host",width="0.9")
    with Cluster("Hugo System",graph_attr=cluster_graph_attr):
        hugo = Custom("Static Site Generator", hugo_icon, imagescale="true")
        markdown = Custom("Content(.md)",markdown_icon ,imagescale="true")
        html = Custom("HTML",html_icon,imagescale="true")
    hugo_system = [ markdown >> Edge(color="black",**edge_attr) >> hugo 
                   >> Edge(color="black", style="dashed", label="Convert",**edge_attr) >> html]
    hugo_system >> Edge(color="black",**edge_attr) >> firebase
    print("Create result to :", output_dir)



