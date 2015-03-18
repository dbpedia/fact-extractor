#!/bin/bash
# call this script with the language you want to work with
# the accepted argument can be a language or a language code, e.g., 'en' OR 'english'
# bash extract_verbs.sh english

set -e

cd ..

if [[ $# -ne 1 ]]; then
    echo "usage: sh $(basename "$0") <LANGUAGE>"
    exit 1
fi

# lowercase argument
LANGUAGE="$(echo $1 | tr '[:upper:]' '[:lower:]')"

# switch statement to select language
case $LANGUAGE in
    "bulgarian" | "bg")
        LANGUAGE="bulgarian"
        LANGCODE="bg"
        MATCH=() # must fill
        ;;
    "chinese" | "zh")
        LANGUAGE="chinese"
        LANGCODE="zh"
        MATCH=() # must fill
        ;;
    "dutch" | "nl")
        LANGUAGE="dutch"
        LANGCODE="nl"
        MATCH=("verbinf" "verbpapa" "verbpastpl" "verbpastsg" "verbpresp" "verbprespl" "verbpressg")
        ;;
    "english" | "en")
        LANGUAGE="english"
        LANGCODE="en"
        MATCH=("VB" "VBD" "VBG" "VBN" "VBP" "VBZ")
    ;;
    "estonian" | "et")
        LANGUAGE="estonian"
        LANGCODE="et"
        MATCH=("Vm------n" "Vmip1s-an" "Vmip2s-an" "Vmip3s-an" "Vmip1p-an" "Vmip2p-an" "Vmip3p-an" "Vmip---ay" "Vmip---pn" "Vmip---py" "Vmii1s-an" "Vmii2s-an" "Vmii3s-an" "Vmii1p-an" "Vmii2p-an" "Vmii3p-an" "Vmii---ay" "Vmii---pn" "Vmmp2s-an" "Vmmp2s-ay" "Vmip---ay" "Vmmp3s-an" "Vmmp1p-an" "Vmmp2p-an" "Vmmp3p-an" "Vmmp---pn" "Vmmp3s-ay" "Vmmp1p-ay" "Vmmp2p-ay" "Vmmp3p-ay" "Vmmp---py" "Vmcp1s-an" "Vmcp2s-an" "Vmcp1s-an" "Vmcp2s-an" "Vmcp3s-an" "Vmcp1p-an" "Vmcp2p-an" "Vmcp3p-an" "Vmcp1p-an" "Vmcp2p-an" "Vmcp3p-an" "Vmcp---ay" "Vmcp---ay" "Vmcp---pn" "Vmcs1s-an" "Vmcs2s-an" "Vmcs1s-an" "Vmcs2s-an" "Vmcs3s-an" "Vmcs1p-an" "Vmcs2p-an" "Vmcs3p-an" "Vmcs1p-an" "Vmcs2p-an" "Vmcs3p-an" "Vmcs---ay" "Vmcs---ay" "Vmcs---pn" "Vmcp---py" "Vmcs---py" "Vmn" "Vmpp---a" "Vmpp---p" "Vmps---a" "Vmps---p" "Vmii---ay" "Vmii---py" "Vmg" "Vmu----a---x" "Vmu----a---2" "Vmu----a---e" "Vmu----a---4" "Vmu----a---5" "Vmu----p" "Vmqp---an" "Vmqp---ay" "Vmqp---pn" "Vmqs---an" "Vmqs---pn" "Vmqp---ay" "Vmqp---py" "Vmqs---ay" "Vmqs---py" "Vaip1s-an" "Vaip2s-an" "Vaip3s-an" "Vaip1p-an" "Vaip2p-an" "Vaip3p-an" "Vaip---ay" "Vaip---pn" "Vaip---py" "Vaii1s-an" "Vaii2s-an" "Vaii3s-an" "Vaii1p-an" "Vaii2p-an" "Vaii3p-an" "Vaii---ay" "Vaii---pn" "Vamp2s-an" "Vamp2s-ay" "Vaip---ay" "Vamp3s-an" "Vamp1p-an" "Vamp2p-an" "Vamp3p-an" "Vamp---pn" "Vamp3s-ay" "Vamp1p-ay" "Vamp2p-ay" "Vamp3p-ay" "Vamp---py" "Vamp---py" "Vamp2s-ay" "Vamp3s-ay" "Vamp1p-ay" "Vamp2p-ay" "Vamp3p-ay" "Vacp1s-an" "Vacp2s-an" "Vacp1s-an" "Vacp2s-an" "Vacp3s-an" "Vacp1p-an" "Vacp2p-an" "Vacp3p-an" "Vacp1p-an" "Vacp2p-an" "Vacp3p-an" "Vacp---ay" "Vacp---ay" "Vacp---pn" "Vacs1s-an" "Vacs2s-an" "Vacs1s-an" "Vacs2s-an" "Vacs3s-an" "Vacs1p-an" "Vacs2p-an" "Vacs3p-an" "Vacs1p-an" "Vacs2p-an" "Vacs3p-an" "Vacs---ay" "Vacs---ay" "Vacs---pn" "Vacp---py" "Vacs---py" "Van" "Vapp---a" "Vapp---p" "Vaps---a" "Vaps---p" "Vaii---ay" "Vaii---py" "Vag" "Vau----a---x" "Vau----a---2" "Vau----a---e" "Vau----a---4" "Vau----a---5" "Vau----p" "Vaqp---an" "Vaqp---ay" "Vaqp---pn" "Vaqs---an" "Vaqs---pn" "Vaqp---ay" "Vaqp---py" "Vaqs---ay" "Vaqs---py" "Va------y" "Voip1s-an" "Voip2s-an" "Voip3s-an" "Voip1p-an" "Voip2p-an" "Voip3p-an" "Voip---pn" "Voip---py" "Voii1s-an" "Voii2s-an" "Voii3s-an" "Voii1p-an" "Voii2p-an" "Voii3p-an" "Voii---pn" "Vomp2s-an" "Vomp2s-ay" "Voip---ay" "Vomp3s-an" "Vomp1p-an" "Vomp2p-an" "Vomp3p-an" "Vomp---pn" "Vomp3s-ay" "Vomp1p-ay" "Vomp2p-ay" "Vomp3p-ay" "Vomp---py" "Vocp1s-an" "Vocp2s-an" "Vocp1s-an" "Vocp2s-an" "Vocp3s-an" "Vocp1p-an" "Vocp2p-an" "Vocp3p-an" "Vocp1p-an" "Vocp2p-an" "Vocp3p-an" "Vocp---ay" "Vocp---pn" "Vocs1s-an" "Vocs2s-an" "Vocs1s-an" "Vocs2s-an" "Vocs3s-an" "Vocs1p-an" "Vocs2p-an" "Vocs3p-an" "Vocs1p-an" "Vocs2p-an" "Vocs3p-an" "Vocs---ay" "Vocs---pn" "Vocp---py" "Vocs---py" "Von" "Vopp---a" "Vopp---p" "Vops---a" "Vops---p" "Voii---ay" "Voii---py" "Vog" "Vou----a---x" "Vou----a---2" "Vou----a---e" "Vou----a---4" "Vou----a---5" "Vou----p" "Voqp---an" "Voqp---pn" "Voqs---an" "Voqs---pn" "Voqp---ay" "Voqp---py" "Voqs---ay" "Voqs---py")
        ;;
    "finnish" | "fi")
        LANGUAGE="finnish"
        LANGCODE="fi"
        MATCH=("V_Cond_Act_ConNeg" "V_Cond_Act_Pl1" "V_Cond_Act_Pl2" "V_Cond_Act_Pl3" "V_Cond_Act_Sg1" "V_Cond_Act_Sg2" "V_Cond_Act_Sg3" "V_Cond_Pass_ConNeg" "V_Cond_Pass_Pe4" "V_Imprt_Act_ConNeg" "V_Imprt_Act_Pl1" "V_Imprt_Act_Pl2" "V_Imprt_Act_Pl3" "V_Imprt_Act_Sg2" "V_Imprt_Act_Sg3" "V_Imprt_Pass_ConNeg" "V_Imprt_Pass_Pe4" "V_Inf1_Lat" "V_Inf1_Tra" "V_Inf1_Tra_PxPl1" "V_Inf1_Tra_PxPl2" "V_Inf1_Tra_PxSg1" "V_Inf1_Tra_PxSg2" "V_Inf2_Act" "V_Inf2_Act_Ine" "V_Inf2_Act_Ine_PxPl1" "V_Inf2_Act_Ine_PxPl2" "V_Inf2_Act_Ine_PxSg1" "V_Inf2_Act_Ine_PxSg2" "V_Inf2_Act_Ins" "V_Inf2_Act_Ins_PxPl1" "V_Inf2_Act_Ins_PxPl2" "V_Inf2_Act_Ins_PxSg1" "V_Inf2_Pass_Ine" "V_Inf3_Abe" "V_Inf3_Abe_PxPl1" "V_Inf3_Abe_PxPl2" "V_Inf3_Abe_PxSg1" "V_Inf3_Act_Ins" "V_Inf3_Ade" "V_Inf3_Ela" "V_Inf3_Ill" "V_Inf3_Ine" "V_Inf3_Pass_Ins" "V_INF5" "V_INF5_PxPl1" "V_INF5_PxPl2" "V_INF5_PxSg1" "V_Neg_Imprt_Act_Pl1" "V_Neg_Imprt_Act_Pl2" "V_Neg_Imprt_Act_Pl3" "V_Neg_Imprt_Act_Sg2" "V_Neg_Imprt_Act_Sg3" "V_Neg_Pl1" "V_Neg_Pl2" "V_Neg_Pl3" "V_Neg_Sg1" "V_Neg_Sg2" "V_Neg_Sg3" "V_Pot_Act_ConNeg" "V_Pot_Act_Pl1" "V_Pot_Act_Pl2" "V_Pot_Act_Pl3" "V_Pot_Act_Sg1" "V_Pot_Act_Sg2" "V_Pot_Act_Sg3" "V_Pot_Pass_ConNeg" "V_Pot_Pass_Pe4" "V_PrfPrc_Act_ConNeg_Pl" "V_PrfPrc_Act_ConNeg_Sg" "V_PrfPrc_Act_Pl1" "V_PrfPrc_Act_Pl2" "V_PrfPrc_Act_Pl3" "V_PrfPrc_Act_Sg1" "V_PrfPrc_Act_Sg2" "V_PrfPrc_Act_Sg3" "V_PrfPrc_Pass_ConNeg" "V_PrfPrc_Pass_Pe4" "V_PrfPrc_Prop_Pass_ConNeg" "V_PrfPrc_Real_Sg" "V_PrfPrc_Roman_Pass_ConNeg" "V_PrfPrc_Sg" "V_Prop_Cond_Act_Sg3" "V_Prop_Imprt_Act_Sg2" "V_Prop_Inf1_Lat" "V_Prop_Inf2_Act_Ine" "V_Prop_Inf3_Ade" "V_Prop_Inf3_Ill" "V_Prop_Prs_Act_ConNeg" "V_Prop_Prs_Act_Pl3" "V_Prop_Prs_Act_Sg1" "V_Prop_Prs_Act_Sg3" "V_Prop_Prs_Pass_ConNeg" "V_Prop_Prs_Pass_Pe4" "V_Prs_Act_ConNeg" "V_Prs_Act_Pl1" "V_Prs_Act_Pl2" "V_Prs_Act_Pl3" "V_Prs_Act_Sg1" "V_Prs_Act_Sg2" "V_Prs_Act_Sg3" "V_Prs_Act_Sg3_pi" "V_Prs_Pass_ConNeg" "V_Prs_Pass_Pe4" "V_REF_Prs_Act" "V_REF_Prs_Act_PxPl1" "V_REF_Prs_Act_PxPl2" "V_REF_Prs_Act_PxSg1" "V_REF_Prs_Pass")
        ;;
    "french" | "fr")
        LANGUAGE="french"
        LANGCODE="fr"
        MATCH=("VER:cond" "VER:futu" "VER:impe" "VER:impf" "VER:infi" "VER:pper" "VER:ppre" "VER:pres" "VER:simp" "VER:subi" "VER:subp")
        ;;
    "galician" | "gl")
        LANGUAGE="galician"
        LANGCODE="gl"
        MATCH=("V0f000" "V0f10p" "V0f20p" "V0f20s" "V0f30p" "V0m10p" "V0m20p" "V0m20s" "V0p0fp" "V0p0fs" "V0p0mp" "V0p0ms" "V0x000" "V0x10p" "V0x20p" "Vci10p" "Vci10s" "Vci20p" "Vci20s" "Vci30p" "Vci30s" "Vcia0s" "Vei10p" "Vei10s" "Vei20p" "Vei20s" "Vei30p" "Vei30s" "Ves10p" "Ves10s" "Ves20p" "Ves20s" "Ves30p" "Ves30s" "Vesa0s" "Vfi10p" "Vfi10s" "Vfi20p" "Vfi20s" "Vfi30p" "Vfi30s" "Vfs10p" "Vfs10s" "Vfs20p" "Vfs20s" "Vfs30p" "Vfs30s" "Vfsa0s" "Vii10p" "Vii10s" "Vii20p" "Vii20s" "Vii30p" "Vii30s" "Viia0s" "Vli10p" "Vli10s" "Vli20p" "Vli20s" "Vli30p" "Vli30s" "Vlia0s" "Vpi10p" "Vpi10s" "Vpi20p" "Vpi20s" "Vpi30p" "Vpi30s" "Vps10p" "Vps10s" "Vps20p" "Vps20s" "Vps30p" "Vps30s" "Vpsa0s")
        ;;
    "german" | "de")
        LANGUAGE="german"
        LANGCODE="de"
        MATCH=("VVFIN" "VVIMP" "VVINF" "VVIZU" "VVPP" "VAFIN" "VAIMP" "VAINF" "VAPP" "VMFIN" "VMINF" "VMPP")
        ;;
    "italian" | "it")
        LANGUAGE="italian"
        LANGCODE="it"
        MATCH=("VER:cimp" "VER:cond" "VER:cpre" "VER:futu" "VER:geru" "VER:impe" "VER:impf"  "VER:infi" "VER:pper" "VER:ppre" "VER:pres" "VER:refl:infi" "VER:remo")
        ;;
    "latin" | "la")
        LANGUAGE="latin"
        LANGCODE="la"
        MATCH=("V:IND" "V:SUB" "V:INF" "V:GER" "V:GED" "V:PTC:nom" "V:PTC:acc" "V:PTC:abl" "V:PTC" "V:SUP:acc" "V:SUP:abl" "V:IMP")
        ;;
    "mongolian" | "mn")
        LANGUAGE="mongolian"
        LANGCODE="mn"
        MATCH=() # must fill
        ;;
    "polish" | "pl")
        LANGUAGE="polish"
        LANGCODE="pl"
        MATCH=() # must fill
        ;;
    "portuguese" | "pt")
        LANGUAGE="portuguese"
        LANGCODE="pt"
        MATCH=() # must fill
        ;;
    "russian" | "ru")
        LANGUAGE="russian"
        LANGCODE="ru"
        MATCH=("Vm--1s----n" "Vm--------d" "Vm-f1p-a-e" "Vm-f1s-a-e" "Vm-f2p-a-e" "Vm-f2s-a-e" "Vm-f3p-a-e" "Vm-f3s-a-e" "Vm------f" "Vmg----a-e" "Vmg----a-p" "Vmgf---a-e" "Vmg----m-e" "Vmg----m-p" "Vmgp---a-p" "Vmgp---m-p" "Vmgs---a-e" "Vmgs---m-e" "Vmi-1p-a-e" "Vmi-1p-a-p" "Vmi-1p-m-e" "Vmi-1s-a-e" "Vmi-1s-a-p" "Vmi-1s-m-e" "Vmi-2p-a-e" "Vmi-2p-a-p" "Vmi-2p-m-e" "Vmi-2p-m-p" "Vmi-2s-a-e" "Vmi-2s-m-p" "Vmif1p-a-e" "Vmif1p-a-p" "Vmif1p-m-e" "Vmif1s-a-e" "Vmif1s-a-p" "Vmif1s-m-e" "Vmif2p-a-e" "Vmif2p-a-p" "Vmif2p-m-e" "Vmif2s-a-e" "Vmif2s-a-p" "Vmif2s-m-e" "Vmif3p-a-e" "Vmif3p-a-p" "Vmif3p-m-e" "Vmif3s-a-e" "Vmif3s-a-p" "Vmif3s-m-e" "Vmi----m" "Vmip1p-a-p" "Vmip1p-m-p" "Vmip1pmpsp" "Vmip1s-a-p" "Vmip1s-m-p" "Vmip2p-a-p" "Vmip2p-m-p" "Vmip2s-a-p" "Vmip2s-m-p" "Vmip3p-a-p" "Vmip3p-m-p" "Vmip3s-a-p" "Vmip3s-m-p" "Vmi--p-a-p" "Vmis3pmpse" "Vmi--sma-e" "Vmi--sna-e" "Vmi--sna-p" "Vmi--snm-e" "Vmi--snm-p" "Vmis-p-a-e" "Vmis-p-a-p" "Vmis-p-m-e" "Vmis-p-m-p" "Vmis-sfa-e" "Vmis-sfa-p" "Vmis-sfm-e" "Vmis-sfm-p" "Vmis-sma-e" "Vmis-sma-p" "Vmis-smm-e" "Vmis-smm-p" "Vmis-sna-e" "Vmis-sna-p" "Vmis-snm-e" "Vmis-snm-p" "Vm--------i" "Vmi" "Vmm-1p-a-e" "Vmm-1p-a-p" "Vmm-2p-a-e" "Vmm-2p-a-p" "Vmm-2p-m-e" "Vmm-2p-m-p" "Vmm-2s-a-e" "Vmm-2s-a-p" "Vmm-2s-m-e" "Vmm-2s-m-p" "Vm-----mf" "Vmn----a-e" "Vmn----a-p" "Vmn----m-e" "Vmn----m-p" "Vm-p1p-a-p" "Vm-p1s-a-p" "Vm-p2p-a-p" "Vm-p2s-a-p" "Vm-p3p-a-p" "Vm-p3s-a-p" "Vm-p3s-m-p" "Vm-p-p-afpi" "Vm-p-p-afpn" "Vm-p-p-mfpi" "Vm-p-p-mfpn" "Vm-p-pnafpi" "Vm-p-pnmfpi" "Vm-p-pnpfpi" "Vmpp-p-afpg" "Vm-p-p-pfpi" "Vm-p-p-pfpn" "Vmpp-p-mfpg" "Vmpp-p-pfpg" "Vmpp-p-pfpi" "Vm-p-p-psp" "Vmpp-sfafpi" "Vmpp-sfafpn" "Vmpp-sfmfpi" "Vmpp-sfpfpi" "Vmpp-sfpfpn" "Vmpp-snafpl" "Vmpp-snmfpl" "Vmpp-snpfpl" "Vmpp-snpsp" "Vm-p-sfafpa" "Vm-p-sfafpi" "Vm-p-sfafpn" "Vm-p-sfmfpa" "Vm-p-sfmfpn" "Vm-p-sfpfpa" "Vm-p-sfpfpn" "Vm-p-sfpsp" "Vm-p-smafpn" "Vm-p-smmfpn" "Vm-p-smpfpn" "Vm-p-snafpd" "Vm-p-snafpg" "Vm-p-snafpn" "Vm-p-snmfpd" "Vm-p-snmfpg" "Vm-p-snmfpn" "Vm-p-snpfpd" "Vm-p-snpfpg" "Vm-p-snpfpn" "Vm-p-snpsp" "Vmps-p-afeg" "Vmps-p-afpg" "Vmps-p-mfeg" "Vmps-p-mfpg" "Vmps-p-pfeg" "Vmps-p-pfei" "Vmps-p-pfpg" "Vmps-p-pse" "Vmps-sfafei" "Vmps-sfafpi" "Vmps-sfmfea" "Vmps-sfmfei" "Vmps-sfmfpi" "Vmps-sfpfea" "Vmps-sfpfei" "Vmps-sfpfen" "Vmps-sfpfpi" "Vmps-sfpse" "Vmps-smpse" "Vmps-smpsp" "Vmps-snafel" "Vmps-snafpl" "Vmps-snmfel" "Vmps-snmfpl" "Vmps-snpfel" "Vmps-snpfpl" "Vmps-snpse" "Vm---sf---n" "Vm---sm-f-g" "Vm---sm---g" "Vm---sm---l" "Vm---sm---n" "Vm---sn---d" "Vm---sn---n" "Vm-s-p-a-e" "Vm-s-p-afei" "Vm-s-p-afen" "Vm-s-p-afe" "Vm-s-p-afpi" "Vm-s-p-afpn" "Vm-s-p-afp" "Vm-s-p-a-p" "Vm-s-p-m-e" "Vm-s-p-mfei" "Vm-s-p-mfen" "Vm-s-p-mfpi" "Vm-s-p-mfpn" "Vm-s-pnafei" "Vm-s-pnafpi" "Vm-s-pnmfei" "Vm-s-pnmfpi" "Vm-s-pnpfei" "Vm-s-pnpfpi" "Vm-s-p-pfei" "Vm-s-p-pfen" "Vm-s-p-pfpi" "Vm-s-p-pfpn" "Vm-s-p-pse" "Vm-s-p-psp" "Vm-s-sfa-e" "Vm-s-sfafea" "Vm-s-sfafei" "Vm-s-sfafen" "Vm-s-sfafe" "Vm-s-sfafpa" "Vm-s-sfafpn" "Vm-s-sfa-p" "Vm-s-sfmfea" "Vm-s-sfmfen" "Vm-s-sfmfpa" "Vm-s-sfmfpn" "Vm-s-sfpfea" "Vm-s-sfpfen" "Vm-s-sfpfpa" "Vm-s-sfpfpn" "Vm-s-sfpse" "Vm-s-sfpsp" "Vm-s-sma-e" "Vm-s-smafen" "Vm-s-smafe" "Vm-s-smafpn" "Vm-s-smafp" "Vm-s-sma-p" "Vm-s-smmfen" "Vm-s-smmfpn" "Vm-s-smpfen" "Vm-s-smpfpn" "Vm-s-smpse" "Vm-s-smpsp" "Vm-s-sna-e" "Vm-s-snafed" "Vm-s-snafeg" "Vm-s-snafen" "Vm-s-snafpd" "Vm-s-snafpg" "Vm-s-snafpn" "Vm-s-sna-p" "Vm-s-snmfed" "Vm-s-snmfeg" "Vm-s-snmfen" "Vm-s-snmfpg" "Vm-s-snmfpn" "Vm-s-snpfed" "Vm-s-snpfeg" "Vm-s-snpfen" "Vm-s-snpfpd" "Vm-s-snpfpg" "Vm-s-snpfpn" "Vm-s-snpse" "Vm-s-snpsp" "Vm")
        ;;
    "slovak" | "sk")
        LANGUAGE="slovak"
        LANGCODE="sk"
        MATCH=() # must fill
        ;;
    "spanish" | "es")
        LANGUAGE="spanish"
        LANGCODE="es"
        MATCH=("VCLIger" "VCLIinf" "VCLIfin" "VEadj" "VEfin" "VEger" "VEinf" "VHadj" "VHfin" "VHger" "VHinf" "VLadj" "VLfin" "VLger" "VLinf" "VMadj" "VMfin" "VMger" "VMinf" "VSadj" "VSfin" "VSger" "VSinf")
        ;;
    "swahili" | "sw")
        LANGUAGE="swahili"
        LANGCODE="sw"
        MATCH=() # must fill
        ;;
    *)
        echo "invalid language parameter: quitting"
        exit 1
        ;;
esac

# download Wikipedia dump
if [ ! -f "$LANGCODE"wiki-latest-pages-articles.xml.bz2 ]; then
    URL="http://download.wikimedia.org/"$LANGCODE"wiki/latest/"$LANGCODE"wiki-latest-pages-articles.xml.bz2"
    echo "[CHECK] downloading Wikipedia dump to " $(pwd)
    wget $URL
    echo "[CHECK] downloaded Wikipedia dump to " $(pwd)
else
    echo "[CHECK] Wikipedia dump already exists in " $(pwd)
fi

# create directory to extract text
if [ ! -d "extracted" ]; then
    mkdir extracted
    echo "[CHECK] extracted directory created in " $(pwd)
else
    echo "[CHECK] extracted directory already exists in " $(pwd)
fi

# extract files (note: check system path to fact-extractor directory)
echo "[CHECK] extracting files"
bzcat "$LANGCODE"wiki-latest-pages-articles.xml.bz2 | fact-extractor/lib/WikiExtractor.py -o extracted
echo "[CHECK] extracted files"

# create directory to split extraction by article
if [ ! -d "corpus" ]; then
    mkdir corpus
    echo "[CHECK] corpus directory created in " $(pwd)
else
    echo "[CHECK] corpus directory already exists in " $(pwd)
fi

# split extracted files with filename as Wiki ID
echo "[CHECK] splitting files"
cat extracted/*/* | (
    HEAD="<doc id=\"([[:digit:]]*)\" url=\"[^\"]*\" title=\"[^\"]*\">"
    TAIL="</doc>"
    NAME="corpus/data"
    while read INPUT
    do
        if [[ $INPUT =~ $HEAD ]]
        then
            NAME="corpus/doc_"${BASH_REMATCH[1]}
            echo $INPUT >> "$NAME"
        else
            echo $INPUT >> "$NAME"
            if [[ $INPUT =~ $TAIL ]]
            then
                NAME="corpus/data"
            fi
        fi
    done
)
echo "[CHECK] split files"

# extract verbs and sort (note: check system path to tree-tagger directory)
echo "[CHECK] extracting verbs"
cat corpus/* | tree-tagger/cmd/tree-tagger-"$LANGUAGE" | ( IFS="|" ; grep --perl-regexp "${MATCH[*]}" ) >> verbs
sort -u verbs > unique-sorted-verbs
echo "[CHECK] extracted verbs"
