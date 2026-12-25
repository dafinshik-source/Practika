package com.example.calc;

import android.app.Activity;
import android.os.Bundle;
import android.widget.EditText;
import android.widget.TextView;

public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        setContentView(R.layout.activity_main);
        int[] buttons = {R.id.add, R.id.sub, R.id.mul, R.id.div};
        char[] ops = {'+', '-', '*', '/'};
        for (int i = 0; i < buttons.length; i++) {
            char op = ops[i];
            findViewById(buttons[i]).setOnClickListener(v -> calculate(op));
        }
    }

    // Читает оба поля, считает и показывает результат
    private void calculate(char op) {
        TextView result = findViewById(R.id.result);
        try {
            double a = read(R.id.a), b = read(R.id.b);
            if (op == '/' && b == 0) {
                result.setText("На ноль делить нельзя");
                return;
            }
            double r = op == '+' ? a + b : op == '-' ? a - b : op == '*' ? a * b : a / b;
            result.setText(String.valueOf(r));
        } catch (NumberFormatException e) {
            result.setText("Введите оба числа");
        }
    }

    private double read(int id) {
        String s = ((EditText) findViewById(id)).getText().toString().replace(',', '.');
        return Double.parseDouble(s);
    }
}
