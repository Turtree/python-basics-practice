

def main():
    # 파이썬에서 파일 읽기
    import json

    infile = 'seoul.json'
    outfile = 'busan.json'
    fd = open(infile, "r", encoding="utf-8")

    data = json.load(fd)
    print(data)

    data["population"] = 9600000
    print(data)

    j_str = json.dumps(data)
    print(j_str)

    fd2 = open(outfile, 'w')
    json.dump(data, fd2)

    fd.close()
    fd2.close()

if __name__ == "__main__":
    main()

