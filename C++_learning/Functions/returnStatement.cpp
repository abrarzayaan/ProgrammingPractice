/*
কনফিউশন ১: "প্যারামিটারকে কীভাবে রিটার্ন করা যায়?" (return x)
*/

#include <iostream>

int identity(int x) {
    return x;
}

int main() {
    int num = 10;
    identity(num);
    std::cout << identity;
    return 0;
}