import sys
from PIL import Image, ImageDraw, ImageFont, ImageColor

def merge_figures(spp_name):
    captions = [u'(a)', u'(b)']
    images = [Image.open(x) for x in [spp_name + '_fxx.jpg', spp_name + '_total_pop.jpg']]
    widths, heights = zip(*(i.size for i in images))
    total_width = sum(widths)
    max_height = max(heights)
    max_height_use = round(max_height * 1.10)
    new_im = Image.new('RGB', (total_width, max_height_use), color='white')
    x_offset = 0
    # will need to change path based upon your machine
    font = ImageFont.truetype("/usr/share/fonts/truetype/freefont/FreeMono.ttf",
                              size=280, encoding="unic")
    
    for im_idx in range(len(images)):
      new_im.paste(images[im_idx], (x_offset, round(max_height_use - max_height)))
      draw = ImageDraw.Draw(new_im)
      draw.text((x_offset, 0), captions[im_idx], 'black', font=font)
      x_offset += images[im_idx].size[0]
    new_im.save('both_' + spp_name + '.jpg')

merge_figures('silver_carp')
merge_figures('crayfish')
merge_figures('nile_tilapia')
merge_figures('lake_trout')
merge_figures('zebra_mussel')
