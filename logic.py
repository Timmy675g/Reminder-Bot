import datetime

daftar_pengingat = []

def tambah_pengingat(user_id, waktu, pesan):
    try:
        target_waktu = datetime.datetime.strptime(waktu, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        target_waktu = datetime.datetime.strptime(waktu, "%Y-%m-%d %H:%M")
    # strptime is used to convert string into a datetime object :O
    # The format : Year - Month - Day Hour : Minute : Second
    pengingat = {
        "waktu" : target_waktu,
        "pesan" : pesan,
        "user_id" : user_id
    }
    daftar_pengingat.append(pengingat)

    return target_waktu