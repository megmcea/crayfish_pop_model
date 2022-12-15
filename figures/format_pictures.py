import sys
from PIL import Image

def merge_figures(spp_name):
    images = [Image.open(x) for x in [spp_name + '_fxx.jpg', spp_name + '_total_pop.jpg']]
    widths, heights = zip(*(i.size for i in images))
    total_width = sum(widths)
    max_height = max(heights)
    new_im = Image.new('RGB', (total_width, max_height))
    x_offset = 0
    for im in images:
      new_im.paste(im, (x_offset,0))
      x_offset += im.size[0]
    new_im.save('both_' + spp_name + '.jpg')

merge_figures('silver_carp')
merge_figures('crayfish')
merge_figures('nile_tilapia')
merge_figures('lake_trout')
merge_figures('zebra_mussel')
