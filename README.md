# 前情提要

專案做多了，總歸必須建立好的文件，方便溝通的同時，也方便記憶。  
所以決定花點時間研究一下，怎麼用程式碼繪製架構圖。 

## Diagrams

我決定使用 Python 的 [Diagrams](https://diagrams.mingrammer.com/) 套件。  
除了原本提供的 icons 很方便，也可以使用自己的圖檔繪製架構圖。  

## 建立python環境

我使用的是 Python 3.11.6  

```
pip install -r "requirements.txt" #套件安裝
```

## 程式碼
| No. | File Name           | Description                     | Functions                                           |
|-----|---------------------|----------------------------------|----------------------------------------------------|
|  1  | `myblog_diagram.py` | Generates the system diagram     | –                                                  |
|  2  | `helper.py`         | Image utility functions          | `resize_image_proportionally`, `add_padding`       |


## 安裝 Graphviz

在 [Diagrams](https://diagrams.mingrammer.com/) 的 Installation 裡有提到還需要安裝 [Graphviz](https://www.graphviz.org/)

[Download Graphviz](https://www.graphviz.org/download/) 

## 使用的圖片來源
1. [Hugo](https://github.com/gohugoio/hugo/blob/master/docs/static/android-chrome-96x96.png)
2. [Markdown](https://github.com/dcurtis/markdown-mark/blob/master/png/208x128.png)
3. [HTML](https://icon-icons.com/icon/HTML5/102567)

## 產出架構圖 

![My Blog](hugo/output/myblog.png)

