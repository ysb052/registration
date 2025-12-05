def registration_all(save_dir,target_template,target_cell,criterion):
    import os 
    #! /usr/lib/cmtk/bin
    os.chdir('/usr/lib/cmtk/bin')
    os.system(f'cmtk registrationx --dofs 12 --min-stepsize 1 -o {save_dir}/rigid.xform {criterion} {target_template}')
    os.system(f'cmtk warpx --fast --grid-spacing 25 --smoothness-constraint-weight 1e-1 --grid-refine 2 --min-stepsize 0.25 --adaptive-fix-thresh 0.25 -o {save_dir}/non_rigid.xform {save_dir}/rigid.xform')
    os.system(f'cmtk reformatx --pad-out 0 -o {save_dir}/result_template.nrrd --floating {target_template} {criterion} {save_dir}/non_rigid.xform')
    os.system(f'cmtk reformatx --pad-out 0 -o {save_dir}/result_cell.nrrd --floating {target_cell} {criterion} {save_dir}/non_rigid.xform')
    os.system(f'cmtk reformatx --pad-out 0 -o {save_dir}/result_cell_2018.nrrd --floating {save_dir}/result_cell.nrrd /volume_3/fly/neurogenetics/seongbong/criterion_img/JRC2018Female/JRC2018_FEMALE_38um_iso_8bit.nrrd /volume_3/fly/neurogenetics/seongbong/criterion_img/JFRC2014_JRC2018F/new/non_rigid.xform')
if __name__ == '__main__':
    import sys 
    save_dir = sys.argv[1]
    target_template = sys.argv[2]
    target_cell = sys.argv[3]
    criterion = sys.argv[4]
    registration_all(save_dir=save_dir,target_template=target_template,target_cell=target_cell,criterion=criterion)


# cmtk registrationx --dofs 12 --min-stepsize 1 -o /data/research/se/flywire/transform_template/LM_to_JRC2018F/220810/rigid.xform /data/research/se/flywire/transform_template/JRC2018_female.nrrd /data/research/se/flywire/transform_template/LM_raw/220810/1002_template_103_167.nrrd
# cmtk warpx --fast --grid-spacing 100 --smoothness-constraint-weight 1e-1 --grid-refine 2 --min-stepsize 0.25 --adaptive-fix-thresh 0.25 -o /data/research/se/flywire/transform_template/LM_to_JRC2018F/220810/nonrigid.xform /data/research/se/flywire/transform_template/LM_to_JRC2018F/220810/rigid.xform
# cmtk reformatx --pad-out 0 -o /data/research/se/flywire/transform_template/LM_to_JRC2018F/220810/regit_template.nrrd --floating /data/research/se/flywire/transform_template/LM_raw/220810/1002_template_103_167.nrrd /data/research/se/flywire/transform_template/JRC2018_female.nrrd /data/research/se/flywire/transform_template/LM_to_JRC2018F/220810/nonrigid.xform
# cmtk reformatx --pad-out 0 -o /data/research/se/flywire/transform_template/LM_to_JRC2018F/220810/regit_cell.nrrd --floating /data/research/se/flywire/transform_template/LM_raw/220810/1002_cell_enhanced.nrrd /data/research/se/flywire/transform_template/JRC2018_female.nrrd /data/research/se/flywire/transform_template/LM_to_JRC2018F/220810/nonrigid.xform