/* Ввод и вывод выполняет process.S, main лишь вызывает функцию. */
void process(void);

int main(void)
{
    process();
    return 0;
}
