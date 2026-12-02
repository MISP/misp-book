rule RWC031_Training_Ransom_Note_Marker
{
    meta:
        description = "Finds an inert training note in the MISP ransomware exercise"
        case_id = "RWC-031"
        scope = "Synthetic training only"
    strings:
        $marker = "RWC-031-TRAINING-NOTE" ascii
        $label = "Example Granite" ascii
    condition:
        all of them
}
