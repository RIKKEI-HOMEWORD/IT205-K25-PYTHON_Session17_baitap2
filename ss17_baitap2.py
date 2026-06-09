import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def parse_product(product):
    """
    Tách chuỗi sản phẩm thành các thành phần.
    Trả về tuple hoặc None nếu dữ liệu lỗi.
    """
    try:
        parts = product.split("-")

        if len(parts) != 4:
            raise IndexError

        product_id = parts[0]
        name = parts[1]

        if not parts[2].isdigit():
            raise ValueError

        price = int(parts[2])
        rating = float(parts[3])

        return product_id, name, price, rating

    except IndexError:
        code = product.split("-")[0]
        print(f"Bỏ qua sản phẩm [{code}] do sai cấu trúc dữ liệu")
        return None

    except ValueError:
        code = product.split("-")[0]
        print(f"Bỏ qua sản phẩm [{code}] do dữ liệu giá hoặc rating không hợp lệ")
        return None


def display_labels(products):
    """
    Hiển thị tem nhãn sản phẩm.
    """
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = (
        "Mã: {id:<10} | "
        "Tên: {name:<20} | "
        "Giá: {price} VND | "
        "Rating: {rating}*"
    )

    for product in products:
        data = parse_product(product)

        if data is None:
            continue

        product_id, name, price, rating = data

        info = {
            "id": product_id,
            "name": name,
            "price": f"{price:,}",
            "rating": rating
        }

        print(template.format_map(info))


def product_sort_key(product):
    """
    Hàm key cho sort.
    Rating giảm dần.
    Nếu rating bằng nhau -> giá tăng dần.
    """
    data = parse_product(product)

    if data is None:
        return (float("inf"), float("inf"))

    _, _, price, rating = data

    return (-rating, price)


def sort_products(products):
    """
    Sắp xếp sản phẩm thông minh.
    """
    products.sort(key=product_sort_key)

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:\n")

    for index, product in enumerate(products, start=1):
        print(f"{index}. {product}")


def calculate_inventory_value(products):
    """
    Tính tổng giá trị kho bằng reduce().
    """
    prices = []

    for product in products:
        data = parse_product(product)

        if data is not None:
            prices.append(data[2])

    if not prices:
        total = 0
    else:
        total = functools.reduce(
            lambda acc, value: acc + value,
            prices
        )

    return total


def display_total_value(products):
    """
    Hiển thị tổng giá trị kho.
    """
    total = calculate_inventory_value(products)

    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")


def show_menu():
    """
    Hiển thị menu.
    """
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
    print("2. Sắp xếp sản phẩm thông minh (sort key)")
    print("3. Tính tổng giá trị kho hàng (reduce)")
    print("4. Đóng hệ thống")
    print("================================================")


def main():
    """
    Hàm điều khiển chương trình.
    """
    while True:
        show_menu()

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            display_labels(product_list)

        elif choice == "2":
            sort_products(product_list)

        elif choice == "3":
            display_total_value(product_list)

        elif choice == "4":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4!")


main()