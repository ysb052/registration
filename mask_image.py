import nrrd 
import numpy as np 
import cv2
import os 
import tifffile as tif 



def mask_image(original_img,mask_imgs,save_path):
    template,header = nrrd.read(original_img)
    masked_template = np.copy(template)
    
    for this_path in mask_imgs:
        this = this_path.split('/')[-1]
        this_mask = tif.imread(this_path)
        st = int(this.split('_')[0][4::])
        ed = this.split('_')[1][:-4]
        
        if ed == 'end':
            ed = np.shape(template)[-1]-1
        ed = int(ed)
        for i in range(st,ed+1):
            this_img = np.transpose(masked_template[:,:,i])
            this_img[~np.isin(this_mask,255)] = 0
            masked_template[:,:,i] = np.transpose(this_img)
    nrrd.write(f'{save_path}/template_masked.nrrd',masked_template,header=header)


if __name__ == "__main__":
    import sys 
    import os 
    original_path = sys.argv[1]
    mask_image_path = sys.argv[2]
    mask_imgs = [os.path.join(mask_image_path,x) for x in os.listdir(mask_image_path) if ('Mask' in x) & ('.tif' in x)]
    save_path = sys.argv[3]
    mask_image(original_img=original_path,mask_imgs=mask_imgs,save_path=save_path)