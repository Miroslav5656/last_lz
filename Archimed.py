def main():
    wat=1000 
    g=10
    m=float(input("Введите массу тела (кг): "))
    v=float(input("Введите объём погружённой части объекта (м³): "))
    plot=float(input("Введите плотность объекта (кг/м³): "))
    arch=g*v*wat #сила архимеда
    tyazh=g*m #cила тяжести
    if tyazh<=arch and plot<=wat: #условие для плавучести
        print("Объект плавучий")
    else:
        print("Объект не плавучий")
if __name__=="__main__":
    main()