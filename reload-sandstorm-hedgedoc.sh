# generate the key from https://docs.sandstorm.io/en/latest/developing/http-apis/.
  # split along `#`; the first part is the key and the second is the domain.
# get the document id from hedgedoc. right click -> "This Frame" -> "Open in new tab" -> copy only the path and not the domain.
curl -i -L "$@" -H 'Authorization: Bearer Ad2gvKwFyn1lHPsCgIw5Vmaj8QEITKFXAgIDDTMKGuZ' https://api-321c81557e1f369d7186ce80500cbddc.edef.sandcats.io/Xvahq3CwQKGjN-krG5jW_A/download
