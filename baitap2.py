donor_age = 16
donor_weight = 55

if donor_age >= 18 and donor_weight >= 50:
    print("ĐỦ ĐIỀU KIỆN")

else:
    print("KHÔNG ĐỦ ĐIỀU KIỆN")

    if donor_age < 18:
        print("Lý do: Chưa đủ 18 tuổi")

    if donor_weight < 50:
        print("Lý do: Cân nặng dưới 50kg")