#include <iostream>
#include "Day80.h"
#define INTEGER int
// #if 0
#if 1
// void Log(const char* message,int bgm)
// void Log(const char* message)
// {
//     std::cout << message << std::endl;
// }
#endif
// int Multiply(int a, int b)
// INTEGER Multiply(INTEGER a,INTEGER b)
static int Multiply(int a , int b)
{
    Log("Multiply");
    // int result = a * b;
    INTEGER result = a * b;
    return result ;
// #include "Day80.h"
}
void InitLog()
{
    // Log("Initialized Log");
    std::cout << "Initialized Log" <<std::endl;
}
// int main() {
INTEGER main() {
    // std::cout<< "Hello World!" << std::endl;
    Multiply(2,8);
    Log("Hello World!");
    // std::cin.get();

    return 0 ;
}