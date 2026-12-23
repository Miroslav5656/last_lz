def main():
    wat = 1000
    g = 10
    m = float(input("Введите массу тела (кг): "))
    v = float(input("Введите объём погружённой части (м³): "))
    plot = float(input("Введите плотность объекта (кг/м³): "))
    arch1=lambda g,v,wat:g*v*wat  # сила Архимеда
    tyazh1=lambda g,m:g*m  # сила тяжести
    bn=lambda tyazh,arch,plot,wat: tyazh<=arch and plot<=wat #для проверки плавучести
    if bn(tyazh1(g,m),arch1(g,v,wat),plot,wat):
        print("Объект плавучий")
    else:
        print("Объект не плавучий")
if __name__ == "__main__":
    main()